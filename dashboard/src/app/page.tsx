"use client";
import Header from "@/components/Header";
import DemoControls from "@/components/DemoControls";
import TimeElapsedChart from "@/components/TimeElapsedChart";
import DataTransferChart from "@/components/DataTransferChart";
import CostChart from "@/components/CostChart";
import HospitalMap from "@/components/HospitalMap";

export default function Home() {
  return (
    <div className="min-h-screen flex flex-col bg-gray-950">
      <Header />
      <main className="flex-1 w-full px-6 py-5 space-y-5 max-w-[1400px] mx-auto">
        {/* Column headers */}
        <div className="grid grid-cols-2 gap-8">
          <div className="text-center">
            <h2 className="text-lg font-semibold text-red-400 tracking-wide">
              Centralized (Chunked)
            </h2>
          </div>
          <div className="text-center">
            <h2 className="text-lg font-semibold text-green-400 tracking-wide">
              Localise (Distributed)
            </h2>
          </div>
        </div>

        <div className="w-full h-px bg-gray-700" />

        {/* 3 charts in a row */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <TimeElapsedChart />
          <DataTransferChart />
          <CostChart />
        </div>

        {/* Full-width map */}
        <HospitalMap />

        {/* Run button at bottom */}
        <DemoControls />
      </main>
    </div>
  );
}
