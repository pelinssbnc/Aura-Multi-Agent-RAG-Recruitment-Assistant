import { useCallback, useEffect, useState } from "react";
import { fetchHealth, type HealthInfo } from "../api";

export function useBackendHealth(pollMs = 15000) {
  const [health, setHealth] = useState<HealthInfo | null>(null);
  const [backendOnline, setBackendOnline] = useState(true);
  const [loading, setLoading] = useState(true);

  const refresh = useCallback(async () => {
    try {
      const data = await fetchHealth();
      setHealth(data);
      setBackendOnline(true);
    } catch {
      setBackendOnline(false);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void refresh();
    const id = window.setInterval(() => void refresh(), pollMs);
    return () => window.clearInterval(id);
  }, [pollMs, refresh]);

  const browserOnline = typeof navigator !== "undefined" ? navigator.onLine : true;

  return {
    health,
    backendOnline,
    browserOnline,
    loading,
    refresh,
  };
}