"use client";

/*
 * Google Identity Services button (sign in with Google, popup flow). Google
 * renders the button inside its own iframe; we only receive the signed ID
 * token and hand it to the API, which verifies it. Nothing here decides who
 * the user is.
 *
 * Renders nothing when NEXT_PUBLIC_GOOGLE_CLIENT_ID is unset, so the email
 * form is the only sign-in path on a deployment that has not configured
 * Google. The variable is read at build time (Next inlines NEXT_PUBLIC_*).
 */

import Script from "next/script";
import { useEffect, useRef, useState } from "react";

const GOOGLE_CLIENT_ID = process.env.NEXT_PUBLIC_GOOGLE_CLIENT_ID?.trim() ?? "";

/** Whether this build offers Google sign-in at all (the forms hide Google chrome when false). */
export const GOOGLE_SIGN_IN_ENABLED = GOOGLE_CLIENT_ID.length > 0;

interface GoogleCredentialResponse {
  credential: string;
}

interface GoogleIdentityApi {
  initialize(config: {
    client_id: string;
    callback: (response: GoogleCredentialResponse) => void;
    auto_select?: boolean;
    cancel_on_tap_outside?: boolean;
  }): void;
  renderButton(
    parent: HTMLElement,
    options: {
      type?: "standard";
      theme?: "outline" | "filled_blue" | "filled_black";
      size?: "large" | "medium" | "small";
      text?: "continue_with" | "signin_with";
      shape?: "rectangular" | "pill";
      logo_alignment?: "left" | "center";
    },
  ): void;
}

declare global {
  interface Window {
    google?: { accounts: { id: GoogleIdentityApi } };
  }
}

interface GoogleSignInButtonProps {
  /** Receives the Google ID token. Called once per completed Google sign-in. */
  onCredential: (credential: string) => void;
}

export function GoogleSignInButton({ onCredential }: GoogleSignInButtonProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const callbackRef = useRef(onCredential);
  const [scriptReady, setScriptReady] = useState(false);

  // Google calls back into the handler it was initialised with; keep that
  // handler current without re-initialising Google on every render.
  useEffect(() => {
    callbackRef.current = onCredential;
  }, [onCredential]);

  useEffect(() => {
    const container = containerRef.current;
    const id = window.google?.accounts.id;
    if (!scriptReady || !container || !id) return;

    id.initialize({
      client_id: GOOGLE_CLIENT_ID,
      callback: (response) => callbackRef.current(response.credential),
      auto_select: false,
      cancel_on_tap_outside: true,
    });
    container.replaceChildren();
    id.renderButton(container, {
      type: "standard",
      theme: "outline",
      size: "large",
      text: "continue_with",
      shape: "rectangular",
      logo_alignment: "left",
    });
  }, [scriptReady]);

  if (!GOOGLE_SIGN_IN_ENABLED) return null;

  return (
    <>
      <Script
        src="https://accounts.google.com/gsi/client"
        strategy="afterInteractive"
        onReady={() => setScriptReady(true)}
      />
      <div ref={containerRef} className="flex min-h-11 w-full justify-center" />
    </>
  );
}

/** The `email` claim of a Google ID token, for display only — the API re-verifies the token. */
export function emailFromGoogleCredential(credential: string): string {
  try {
    const payload = credential.split(".")[1] ?? "";
    const base64 = payload.replace(/-/g, "+").replace(/_/g, "/");
    const claims = JSON.parse(atob(base64)) as { email?: unknown };
    return typeof claims.email === "string" ? claims.email : "";
  } catch {
    return "";
  }
}
