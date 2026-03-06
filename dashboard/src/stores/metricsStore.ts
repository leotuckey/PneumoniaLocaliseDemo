import { create } from "zustand";
import { MetricPoint, DemoMode, RunStatus } from "@/lib/types";
import { EC2_COST_PER_HOUR, S3_GET_COST_PER_1000, S3_TRANSFER_COST_PER_GB } from "@/lib/constants";

interface MetricsState {
  mode: DemoMode;
  status: RunStatus;
  baselinePoints: MetricPoint[];
  localisePoints: MetricPoint[];

  setMode: (mode: DemoMode) => void;
  setStatus: (status: RunStatus) => void;
  addBaselinePoint: (point: MetricPoint) => void;
  addLocalisePoint: (point: MetricPoint) => void;
  reset: () => void;
}

export const useMetricsStore = create<MetricsState>((set) => ({
  mode: "replay",
  status: "idle",
  baselinePoints: [],
  localisePoints: [],

  setMode: (mode) => set({ mode }),
  setStatus: (status) => set({ status }),
  addBaselinePoint: (point) =>
    set((state) => ({ baselinePoints: [...state.baselinePoints, point] })),
  addLocalisePoint: (point) =>
    set((state) => ({ localisePoints: [...state.localisePoints, point] })),
  reset: () => set({ baselinePoints: [], localisePoints: [], status: "idle" }),
}));

export function computeCost(point: MetricPoint): number {
  const ec2 = (point.elapsed_seconds / 3600) * EC2_COST_PER_HOUR;
  const s3Get = (point.s3_requests / 1000) * S3_GET_COST_PER_1000;
  const s3Transfer = (point.bytes_downloaded / 1e9) * S3_TRANSFER_COST_PER_GB;
  return ec2 + s3Get + s3Transfer;
}
