"use client";
import { useMetricsStore } from "@/stores/metricsStore";
import MetricsChart from "./MetricsChart";
import { useMemo } from "react";

export default function TimeElapsedChart() {
  const baselinePoints = useMetricsStore((s) => s.baselinePoints);
  const localisePoints = useMetricsStore((s) => s.localisePoints);

  const data = useMemo(() => {
    const maxLen = Math.max(baselinePoints.length, localisePoints.length);
    const result = [];
    for (let i = 0; i < maxLen; i++) {
      result.push({
        elapsed: i,
        baseline: i < baselinePoints.length ? baselinePoints[i].images_processed : undefined,
        localise: i < localisePoints.length ? localisePoints[i].images_processed : undefined,
      });
    }
    return result;
  }, [baselinePoints, localisePoints]);

  return (
    <MetricsChart
      title="Images Processed"
      data={data}
      yLabel="Images"
      yFormatter={(v) => `${Math.round(v)}`}
    />
  );
}
