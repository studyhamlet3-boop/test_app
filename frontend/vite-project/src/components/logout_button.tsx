import { useEffect, useRef, useState } from "react";
import "./logout_button.css";
import { apiFetch } from "../api/clients";

export default function LogoutButton() {
  const [armed, setArmed] = useState(false);
  const [busy, setBusy] = useState(false);
  const timer = useRef<number | undefined>(undefined);

  // Clear the reset timer if the button unmounts
  useEffect(() => () => window.clearTimeout(timer.current), []);

  async function doLogout() {
    setBusy(true);
    try {
      await apiFetch("/users/logout", { method: "POST" }, { redirectOnUnauthorized: true });
    } catch (error) {
      console.error(error);
    }
    window.location.href = "/login";
  }

  function handleClick() {
    if (busy) return;

    if (!armed) {
      setArmed(true);
      timer.current = window.setTimeout(() => setArmed(false), 3000);
    } else {
      window.clearTimeout(timer.current);
      doLogout();
    }
  }

  const label = busy ? "Logging out…" : armed ? "Confirm?" : "Log out";

  return (
    <button
      className={`logout${armed ? " confirming" : ""}`}
      type="button"
      onClick={handleClick}
      disabled={busy}
    >
      <svg viewBox="0 0 24 24" aria-hidden="true">
        <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path>
        <polyline points="16 17 21 12 16 7"></polyline>
        <line x1="21" y1="12" x2="9" y2="12"></line>
      </svg>
      <span>{label}</span>
    </button>
  );
}