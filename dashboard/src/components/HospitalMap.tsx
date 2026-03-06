"use client";
import { ComposableMap, Geographies, Geography, Marker } from "react-simple-maps";
import { HOSPITALS } from "@/lib/constants";
import { useMetricsStore } from "@/stores/metricsStore";

const GEO_URL = "https://cdn.jsdelivr.net/npm/us-atlas@3/states-10m.json";

export default function HospitalMap() {
  const status = useMetricsStore((s) => s.status);
  const isActive = status === "running";

  return (
    <div className="bg-gray-800/50 rounded-xl p-4 border border-gray-700">
      <ComposableMap
        projection="geoAlbersUsa"
        projectionConfig={{ scale: 1000 }}
        width={900}
        height={500}
        style={{ width: "100%", height: "auto" }}
      >
        <Geographies geography={GEO_URL}>
          {({ geographies }) =>
            geographies.map((geo) => (
              <Geography
                key={geo.rsmKey}
                geography={geo}
                fill="#1f2937"
                stroke="#374151"
                strokeWidth={0.5}
              />
            ))
          }
        </Geographies>
        {HOSPITALS.map((hospital) => (
          <Marker key={hospital.id} coordinates={hospital.coords}>
            <circle
              r={6}
              fill={isActive ? "#22c55e" : "#6b7280"}
              className={isActive ? "animate-pulse" : ""}
            />
            <circle r={3} fill="white" />
            <text
              textAnchor="middle"
              y={-12}
              style={{ fontSize: 10, fill: "#d1d5db", fontWeight: 500 }}
            >
              {hospital.name}
            </text>
          </Marker>
        ))}
      </ComposableMap>
    </div>
  );
}
