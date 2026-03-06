"use client";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";
import { COLORS } from "@/lib/constants";

interface ChartDataPoint {
  elapsed: number;
  baseline?: number;
  localise?: number;
}

interface MetricsChartProps {
  title: string;
  data: ChartDataPoint[];
  yLabel: string;
  yFormatter?: (value: number) => string;
}

export default function MetricsChart({ title, data, yLabel, yFormatter }: MetricsChartProps) {
  return (
    <div className="bg-gray-800 rounded-xl p-4 border border-gray-700">
      <h3 className="text-sm font-medium text-gray-300 mb-3">{title}</h3>
      <ResponsiveContainer width="100%" height={220}>
        <LineChart data={data} margin={{ top: 5, right: 20, left: 10, bottom: 5 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
          <XAxis
            dataKey="elapsed"
            stroke="#9ca3af"
            fontSize={11}
            label={{ value: "Seconds", position: "insideBottom", offset: -2, fill: "#9ca3af", fontSize: 11 }}
          />
          <YAxis
            stroke="#9ca3af"
            fontSize={11}
            tickFormatter={yFormatter}
            label={{ value: yLabel, angle: -90, position: "insideLeft", fill: "#9ca3af", fontSize: 11 }}
          />
          <Tooltip
            contentStyle={{ backgroundColor: "#1f2937", border: "1px solid #374151", borderRadius: "8px" }}
            labelStyle={{ color: "#9ca3af" }}
            formatter={(value: number) => yFormatter ? yFormatter(value) : value.toFixed(2)}
            labelFormatter={(label) => `${label}s`}
          />
          <Legend />
          <Line
            type="monotone"
            dataKey="baseline"
            stroke={COLORS.baseline}
            strokeWidth={2}
            dot={false}
            name="Baseline (Chunking)"
          />
          <Line
            type="monotone"
            dataKey="localise"
            stroke={COLORS.localise}
            strokeWidth={2}
            dot={false}
            name="Localise"
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
