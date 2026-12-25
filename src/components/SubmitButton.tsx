"use client";

import type { ReactNode } from "react";
import { useFormStatus } from "react-dom";

/** A form button that answers the tap at once, and cannot be pressed twice while the form is being sent. */
export function SubmitButton({ children, className }: { children: ReactNode; className?: string }) {
  const { pending } = useFormStatus();
  return (
    <button type="submit" disabled={pending} aria-busy={pending} className={`${className ?? ""} disabled:opacity-70`}>
      {pending ? "Please wait…" : children}
    </button>
  );
}
