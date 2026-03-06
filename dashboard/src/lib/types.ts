export interface MetricPoint {
  elapsed_seconds: number;
  bytes_downloaded: number;
  s3_requests: number;
  images_processed: number;
  loss: number;
  accuracy: number;
  status: "downloading" | "training" | "complete";
}

export interface RunMetrics {
  runner_id: "baseline" | "localise";
  points: MetricPoint[];
}

export interface GoldenRunData {
  baseline: MetricPoint[];
  localise: MetricPoint[];
}

export type DemoMode = "replay" | "live";
export type RunStatus = "idle" | "running" | "complete";
