import { useEffect, useState } from "react";

const API_BASE_URL = (
    import.meta.env.VITE_API_URL || "http://localhost:8000/api"
).replace(/\/+$/, "");

export function getApiUrl(path) {
    return `${API_BASE_URL}/${path.replace(/^\/+/, "")}`;
}

export async function fetchApiCollection(path, signal) {
    const response = await fetch(getApiUrl(path), { signal });

    if (!response.ok) {
        throw new Error(`API request failed with status ${response.status}`);
    }

    const data = await response.json();
    if (!Array.isArray(data)) {
        throw new Error("API response was not a collection");
    }

    return data;
}

export function useApiCollection(path, intervalMs = 30000) {
    const [data, setData] = useState([]);
    const [error, setError] = useState("");
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        let active = true;
        let controller;

        const load = async () => {
            controller?.abort();
            controller = new AbortController();

            try {
                const nextData = await fetchApiCollection(
                    path,
                    controller.signal,
                );

                if (active) {
                    setData(nextData);
                    setError("");
                }
            } catch (requestError) {
                if (
                    active &&
                    requestError.name !== "AbortError"
                ) {
                    setError("Unable to load the latest content.");
                }
            } finally {
                if (active) {
                    setLoading(false);
                }
            }
        };

        load();
        const interval = window.setInterval(load, intervalMs);

        return () => {
            active = false;
            window.clearInterval(interval);
            controller?.abort();
        };
    }, [path, intervalMs]);

    return { data, error, loading };
}
