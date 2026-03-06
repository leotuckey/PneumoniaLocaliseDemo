"use client";
import { useMetricsStore } from "@/stores/metricsStore";
import MetricsChart from "./MetricsChart";
import { useMemo } from "react";

export default function DataTransferChart() {
  const baselinePoints = useMetricsStore((s) => s.baselinePoints);
  const localisePoints = useMetricsStore((s) => s.localisePoints);

  const data = useMemo(() => {
    const maxLen = Math.max(baselinePoints.length, localisePoints.length);
    const result = [];
    for (let i = 0; i < maxLen; i++) {
      result.push({
        elapsed: i,
        baseline: i < baselinePoints.length ? baselinePoints[i].bytes_downloaded / 1e9 : undefined,
        localise: i < localisePoints.length ? localisePoints[i].bytes_downloaded / 1e9 : undefined,
      });
    }
    return result;
  }, [baselinePoints, localisePoints]);

  return (
    <MetricsChart
      title="Cumulative Data Transfer"
      data={data}
      yLabel="GB"
      yFormatter={(v) => `${v.toFixed(1)} GB`}
    />
  );
}
