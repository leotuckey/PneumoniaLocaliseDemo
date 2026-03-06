"use client";

export default function Header() {
  return (
    <header className="bg-gray-900/80 border-b border-gray-800 px-6 py-3">
      <div className="flex items-center justify-between max-w-[1400px] mx-auto">
        <h1 className="text-lg font-bold text-white">
          Pneumonia Detection — Training Comparison
        </h1>
        <p className="text-gray-500 text-xs">
          RSNA Chest X-Ray Dataset — 5 Hospitals
        </p>
      </div>
    </header>
  );
}
