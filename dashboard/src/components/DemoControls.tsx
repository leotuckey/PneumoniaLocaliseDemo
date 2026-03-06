"use client";
import { useMetricsStore } from "@/stores/metricsStore";
import { useReplayMode } from "@/hooks/useReplayMode";
import StatusBadge from "./StatusBadge";

export default function DemoControls() {
  const { mode, status, setMode, reset } = useMetricsStore();
  const replay = useReplayMode();

  const handleRun = () => {
    if (mode === "replay") {
      replay.start();
    }
    // Live mode: TODO — connect via WebSocket
  };

  const handleReset = () => {
    replay.stop();
    reset();
  };

  return (
    <div className="flex flex-col items-center gap-3 py-2">
      <div className="flex items-center gap-4">
        <button
          onClick={handleRun}
          disabled={status === "running"}
          className="bg-blue-600 hover:bg-blue-500 disabled:bg-gray-600 disabled:cursor-not-allowed text-white text-lg font-bold px-10 py-3 rounded-lg transition-colors shadow-lg shadow-blue-600/20"
        >
          Run Both Models
        </button>

        <button
          onClick={handleReset}
          className="bg-gray-700 hover:bg-gray-600 text-white text-sm px-5 py-3 rounded-lg transition-colors"
        >
          Reset
        </button>

        <StatusBadge status={status} />
      </div>

      <div className="flex items-center gap-3">
        <div className="flex items-center gap-2">
          <label className="text-xs text-gray-500">Mode:</label>
          <select
            value={mode}
            onChange={(e) => {
              handleReset();
              setMode(e.target.value as "replay" | "live");
            }}
            className="bg-gray-800 text-gray-300 text-xs rounded px-2 py-1 border border-gray-700"
            disabled={status === "running"}
          >
            <option value="replay">Replay</option>
            <option value="live">Live</option>
          </select>
        </div>

        {status === "complete" && (
          <span className="text-xs text-green-400">
            Run complete — compare the results above
          </span>
        )}
      </div>
    </div>
  );
}
