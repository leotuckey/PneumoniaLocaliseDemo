"use client";
import { RunStatus } from "@/lib/types";

const STATUS_CONFIG: Record<RunStatus, { label: string; color: string }> = {
  idle: { label: "Idle", color: "bg-gray-600" },
  running: { label: "Running", color: "bg-green-500 animate-pulse" },
  complete: { label: "Complete", color: "bg-blue-500" },
};

export default function StatusBadge({ status }: { status: RunStatus }) {
  const config = STATUS_CONFIG[status];
  return (
    <span className={`inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-medium text-white ${config.color}`}>
      <span className="w-1.5 h-1.5 rounded-full bg-white" />
      {config.label}
    </span>
  );
}
