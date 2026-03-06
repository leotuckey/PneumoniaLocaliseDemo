import { API_BASE_URL } from "./constants";
import { GoldenRunData } from "./types";

export async function fetchReplayData(): Promise<GoldenRunData> {
  const res = await fetch("/golden_run.json");
  if (!res.ok) throw new Error("Failed to load replay data");
  return res.json();
}

export async function startRun(mode: "baseline" | "both"): Promise<void> {
  await fetch(`${API_BASE_URL}/run`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ mode }),
  });
}

export async function stopRun(): Promise<void> {
  await fetch(`${API_BASE_URL}/stop`, { method: "POST" });
}
