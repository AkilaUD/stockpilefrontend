"use client";

/*
 * Why this file is a client component (§15 rule 3): it submits credentials
 * and reacts to the session (fields, banners, navigation) — interactivity.
 *
 * Validation split, and why each half exists:
 *   - client (validateLogin): the UX layer — same messages the server would
 *     send, before the round trip; mirrors AuthenticationValidators.cs
 *     exactly (1.51);
 *   - server: the 422 VALIDATION_FAILED envelope's fieldErrors are mapped
 *     back onto the fields (fieldErrorsToRecord) so the wire stays the
 *     authority. Everything that is NOT a field failure renders as the §47
 *     banner — INVALID_CREDENTIALS, ACCOUNT_LOCKED, RATE_LIMITED with the
 *     live Retry-After, network, timeout.
 *
 * `noValidate` is deliberate: our validator owns the messages, and the
 * browser's native bubbles would both bypass them and block submission.
 *
 * Google sign-in sits above the form. A Google account that has never been
 * linked to an existing password account answers GOOGLE_LINK_REQUIRED: the
 * form then asks for that password once and submits it with the same Google
 * credential (the API verifies both).
 *
 * Hand-rolled state, not react-hook-form: this page is on a PUBLIC route
 * (200 KB gzip first load, design-system §11) and the library stack costs
 * ~100 KB for two fields — see lib/validation/auth.ts.
 */

import { PasswordInput } from "@/components/auth/password-input";
import {
  emailFromGoogleCredential,
  GOOGLE_SIGN_IN_ENABLED,
  GoogleSignInButton,
} from "@/components/auth/google-sign-in-button";
import { useId, useState, type ChangeEvent, type FormEvent } from "react";
import { useTranslations } from "next-intl";
import { Link, useRouter } from "@/i18n/navigation";
import { useSession } from "@/components/providers/session-provider";
import { Button } from "@/components/ui/button";
import { FormField, fieldControlClassName } from "@/components/ui/form-field";
import { ApiClientError, resolveErrorCopy } from "@/lib/api";
import {
  fieldErrorsToRecord,
  type FieldFailures,
  type LoginValues,
  validateLogin,
} from "@/lib/validation/auth";

/** A Google sign-in waiting for the existing account's password (GOOGLE_LINK_REQUIRED). */
interface PendingGoogleLink {
  credential: string;
  email: string;
}

/*
 * `registerHref` exists because one identity system serves both audiences
 * (see /supplier-login): the supplier-framed sign-in must offer supplier
 * registration, not the buyer form. Default keeps the buyer page unchanged.
 */
export function LoginForm({ registerHref = "/register" }: { registerHref?: string }) {
  const { login, loginWithGoogle } = useSession();
  const router = useRouter();
  const tValidation = useTranslations("auth.validation");
  const tAuth = useTranslations("auth");
  const tErrors = useTranslations("errors");
  const tLabels = useTranslations("common.labels");
  const tActions = useTranslations("common.actions");
  const tA11y = useTranslations("a11y");
  const emailId = useId();
  const passwordId = useId();

  const [values, setValues] = useState<LoginValues>({ email: "", password: "" });
  const [fieldErrors, setFieldErrors] = useState<FieldFailures>({});
  const [banner, setBanner] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [pendingGoogle, setPendingGoogle] = useState<PendingGoogleLink | null>(null);

  const setField = (field: keyof LoginValues) => (event: ChangeEvent<HTMLInputElement>) => {
    const value = event.target.value;
    setValues((previous) => ({ ...previous, [field]: value }));
    setFieldErrors((previous) => (previous[field] ? { ...previous, [field]: undefined } : previous));
  };

  const onGoogleCredential = async (credential: string): Promise<void> => {
    if (submitting) return;
    setBanner(null);
    setSubmitting(true);
    try {
      await loginWithGoogle({ credential });
      router.replace("/");
    } catch (error) {
      if (error instanceof ApiClientError && error.envelope?.code === "GOOGLE_LINK_REQUIRED") {
        const email = emailFromGoogleCredential(credential);
        setValues({ email, password: "" });
        setFieldErrors({});
        setPendingGoogle({ credential, email });
      } else {
        setBanner(resolveErrorCopy(tErrors, error));
      }
    } finally {
      setSubmitting(false);
    }
  };

  const cancelGoogleLink = (): void => {
    setPendingGoogle(null);
    setValues({ email: "", password: "" });
    setFieldErrors({});
    setBanner(null);
  };

  const submitGoogleLink = async (link: PendingGoogleLink): Promise<void> => {
    const failures = validateLogin(values, tValidation);
    setFieldErrors(failures);
    if (Object.values(failures).some(Boolean)) return;

    setBanner(null);
    setSubmitting(true);
    try {
      await loginWithGoogle({ credential: link.credential, password: values.password });
      router.replace("/");
    } catch (error) {
      setBanner(resolveErrorCopy(tErrors, error));
    } finally {
      setSubmitting(false);
    }
  };

  const onSubmit = async (event: FormEvent<HTMLFormElement>): Promise<void> => {
    event.preventDefault();
    if (pendingGoogle) {
      await submitGoogleLink(pendingGoogle);
      return;
    }

    const failures = validateLogin(values, tValidation);
    setFieldErrors(failures);
    if (Object.values(failures).some(Boolean)) return;

    setBanner(null);
    setSubmitting(true);
    try {
      await login(values);
      router.replace("/");
    } catch (error) {
      if (error instanceof ApiClientError && error.envelope?.code === "VALIDATION_FAILED") {
        const server = fieldErrorsToRecord(error.envelope.fieldErrors, tValidation);
        setFieldErrors((previous) => ({ ...previous, ...server }));
        if (Object.keys(server).length === 0) setBanner(resolveErrorCopy(tErrors, error));
      } else {
        setBanner(resolveErrorCopy(tErrors, error));
      }
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <>
      {GOOGLE_SIGN_IN_ENABLED && (
        <div className="mb-5 flex flex-col gap-5">
          {pendingGoogle ? (
            <div className="rounded-md border border-line bg-surface-recessed p-4">
              <p className="type-body-sm font-semibold text-ink">{tAuth("googleLinkTitle")}</p>
              <p className="type-meta mt-1 text-ink-muted">{tAuth("googleLinkBody")}</p>
            </div>
          ) : (
            <>
              <GoogleSignInButton onCredential={onGoogleCredential} />
              <div className="flex items-center gap-3 type-meta text-ink-muted">
                <span aria-hidden className="h-px flex-1 bg-line" />
                <span>{tAuth("googleOr")}</span>
                <span aria-hidden className="h-px flex-1 bg-line" />
              </div>
            </>
          )}
        </div>
      )}

      <form noValidate aria-busy={submitting} onSubmit={onSubmit} className="flex flex-col gap-5">
        {banner && (
          <p role="alert" className="type-meta rounded-sm border border-danger/30 bg-danger/5 p-3 text-danger">
            {banner}
          </p>
        )}

        <div className="flex flex-col gap-5">
          <FormField
            id={emailId}
            label={tLabels("email")}
            required
            requiredText={tA11y("requiredField")}
            error={fieldErrors.email}
          >
            {(control) => (
              <input
                {...control}
                type="email"
                autoComplete="email"
                inputMode="email"
                value={values.email}
                onChange={setField("email")}
                disabled={submitting}
                readOnly={pendingGoogle !== null}
                className={fieldControlClassName}
              />
            )}
          </FormField>

          <FormField
            id={passwordId}
            label={tLabels("password")}
            required
            requiredText={tA11y("requiredField")}
            error={fieldErrors.password}
          >
            {(control) => (
              <PasswordInput
                {...control}
                autoComplete="current-password"
                value={values.password}
                onChange={setField("password")}
                disabled={submitting}
                className={fieldControlClassName}
              />
            )}
          </FormField>
        </div>

        <div className="flex flex-col gap-3">
          <Button type="submit" fullWidth disabled={submitting}>
            {pendingGoogle ? tAuth("googleLinkSubmit") : tActions("signIn")}
          </Button>
          {pendingGoogle ? (
            <button
              type="button"
              onClick={cancelGoogleLink}
              disabled={submitting}
              className="type-meta text-left text-ink underline underline-offset-2 hover:text-ink-strong"
            >
              {tAuth("googleLinkCancel")}
            </button>
          ) : (
            <p className="type-meta text-ink-muted">
              <Link href="/forgot-password" className="text-ink underline underline-offset-2 hover:text-ink-strong">
                {tAuth("forgotLink")}
              </Link>
            </p>
          )}
        </div>

        <p className="type-body-sm border-t border-line pt-4 text-ink-muted">
          {tAuth("noAccount")}{" "}
          <Link href={registerHref} className="font-medium text-ink underline underline-offset-2 hover:text-ink-strong">
            {tActions("register")}
          </Link>
        </p>
      </form>
    </>
  );
}
