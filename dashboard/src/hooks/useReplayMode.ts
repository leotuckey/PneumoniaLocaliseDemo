"use client";
import { useCallback, useRef } from "react";
import { useMetricsStore } from "@/stores/metricsStore";
import { fetchReplayData } from "@/lib/api";
import { MetricPoint } from "@/lib/types";

export function useReplayMode() {
  const { addBaselinePoint, addLocalisePoint, setStatus, reset } = useMetricsStore();
  const timerRef = useRef<ReturnType<typeof setInterval> | null>(null);
  const indexRef = useRef(0);

  const stop = useCallback(() => {
    if (timerRef.current) {
      clearInterval(timerRef.current);
      timerRef.current = null;
    }
  }, []);

  const start = useCallback(async () => {
    reset();
    setStatus("running");
    indexRef.current = 0;

    const data = await fetchReplayData();
    const baselineData = data.baseline;
    const localiseData = data.localise;
    const maxLen = Math.max(baselineData.length, localiseData.length);

    timerRef.current = setInterval(() => {
      const i = indexRef.current;
      if (i >= maxLen) {
        stop();
        setStatus("complete");
        return;
      }

      if (i < baselineData.length) {
        addBaselinePoint(baselineData[i]);
      }
      if (i < localiseData.length) {
        addLocalisePoint(localiseData[i]);
      }

      indexRef.current++;
    }, 1000);
  }, [addBaselinePoint, addLocalisePoint, setStatus, reset, stop]);

  return { start, stop };
}
