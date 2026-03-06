export const HOSPITALS = [
  { id: "chicago", name: "Chicago", coords: [-87.6298, 41.8781] as [number, number] },
  { id: "houston", name: "Houston", coords: [-95.3698, 29.7604] as [number, number] },
  { id: "nyc", name: "New York", coords: [-74.006, 40.7128] as [number, number] },
  { id: "seattle", name: "Seattle", coords: [-122.3321, 47.6062] as [number, number] },
  { id: "denver", name: "Denver", coords: [-104.9903, 39.7392] as [number, number] },
] as const;

export const COLORS = {
  baseline: "#ef4444",
  localise: "#22c55e",
  baselineLight: "#fca5a5",
  localiseLight: "#86efac",
} as const;

export const EC2_COST_PER_HOUR = 0.526;
export const S3_GET_COST_PER_1000 = 0.0004;
export const S3_TRANSFER_COST_PER_GB = 0.09;

export const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
