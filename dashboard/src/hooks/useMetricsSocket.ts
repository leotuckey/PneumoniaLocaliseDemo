"use client";
import { useCallback, useRef } from "react";
import { useMetricsStore } from "@/stores/metricsStore";
import { API_BASE_URL } from "@/lib/constants";

export function useMetricsSocket() {
  const { addBaselinePoint, addLocalisePoint, setStatus } = useMetricsStore();
  const wsRef = useRef<WebSocket | null>(null);

  const connect = useCallback(() => {
    const wsUrl = API_BASE_URL.replace(/^http/, "ws") + "/ws/dashboard";
    const ws = new WebSocket(wsUrl);

    ws.onmessage = (event) => {
      const msg = JSON.parse(event.data);
      if (msg.runner_id === "baseline") {
        addBaselinePoint(msg);
      } else if (msg.runner_id === "localise") {
        addLocalisePoint(msg);
      }
      if (msg.status === "complete") {
        setStatus("complete");
      }
    };

    ws.onopen = () => setStatus("running");
    ws.onclose = () => {};

    wsRef.current = ws;
  }, [addBaselinePoint, addLocalisePoint, setStatus]);

  const disconnect = useCallback(() => {
    wsRef.current?.close();
    wsRef.current = null;
  }, []);

  return { connect, disconnect };
}
