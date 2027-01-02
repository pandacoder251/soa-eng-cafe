import { useEffect, useState } from "react";

const API_BASE_URL = (
    import.meta.env.VITE_API_URL ||
    (import.meta.env.DEV
        ? "/api"
        : "https://soa-eng-cafe.onrender.com/api")
).replace(/\/+$/, "");

export function getApiUrl(path) {
    return `${API_BASE_URL}/${path.replace(/^\/+/, "")}`;
}

async function fetchJson(path, signal) {
    const response = await fetch(getApiUrl(path), { signal });

    if (!response.ok) {
        throw new Error(`API request failed with status ${response.status}`);
    }

    return response.json();
}

export async function fetchApiCollection(path, signal) {
    const data = await fetchJson(path, signal);

    if (!Array.isArray(data)) {
        throw new Error("API response was not a collection");
    }

    return data;
}

export async function fetchApiObject(path, signal) {
    const data = await fetchJson(path, signal);

    if (!data || Array.isArray(data) || typeof data !== "object") {
        throw new Error("API response was not an object");
    }

    return data;
}

export function useApiCollection(path, intervalMs = 300000) {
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
        const refreshWhenVisible = () => {
            if (!document.hidden) {
                load();
            }
        };
        const interval = window.setInterval(
            refreshWhenVisible,
            intervalMs,
        );
        document.addEventListener(
            "visibilitychange",
            refreshWhenVisible,
        );

        return () => {
            active = false;
            window.clearInterval(interval);
            document.removeEventListener(
                "visibilitychange",
                refreshWhenVisible,
            );
            controller?.abort();
        };
    }, [path, intervalMs]);

    return { data, error, loading };
}

export function useApiObject(path, intervalMs = 300000) {
    const [data, setData] = useState({});
    const [error, setError] = useState("");
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        let active = true;
        let controller;

        const load = async () => {
            controller?.abort();
            controller = new AbortController();

            try {
                const nextData = await fetchApiObject(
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
        const refreshWhenVisible = () => {
            if (!document.hidden) {
                load();
            }
        };
        const interval = window.setInterval(
            refreshWhenVisible,
            intervalMs,
        );
        document.addEventListener(
            "visibilitychange",
            refreshWhenVisible,
        );

        return () => {
            active = false;
            window.clearInterval(interval);
            document.removeEventListener(
                "visibilitychange",
                refreshWhenVisible,
            );
            controller?.abort();
        };
    }, [path, intervalMs]);

    return { data, error, loading };
}
