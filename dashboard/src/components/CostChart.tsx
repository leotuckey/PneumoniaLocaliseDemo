"use client";
import { useMetricsStore, computeCost } from "@/stores/metricsStore";
import MetricsChart from "./MetricsChart";
import { useMemo } from "react";

export default function CostChart() {
  const baselinePoints = useMetricsStore((s) => s.baselinePoints);
  const localisePoints = useMetricsStore((s) => s.localisePoints);

  const data = useMemo(() => {
    const maxLen = Math.max(baselinePoints.length, localisePoints.length);
    const result = [];
    for (let i = 0; i < maxLen; i++) {
      result.push({
        elapsed: i,
        baseline: i < baselinePoints.length ? computeCost(baselinePoints[i]) : undefined,
        localise: i < localisePoints.length ? computeCost(localisePoints[i]) : undefined,
      });
    }
    return result;
  }, [baselinePoints, localisePoints]);

  return (
    <MetricsChart
      title="Cumulative Cost"
      data={data}
      yLabel="USD"
      yFormatter={(v) => `$${v.toFixed(3)}`}
    />
  );
}
