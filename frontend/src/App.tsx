import { useState } from "react";

type VinResponse = {
    vin: string;
    year?: string | number | null;
    make?: string | null;
    model?: string | null;
};

export default function VinLookup() {
    const [vin, setVin] = useState("");
    const [data, setData] = useState<VinResponse | null>(null);
    const [err, setErr] = useState<string | null>(null);
    const [loading, setLoading] = useState(false);

    async function submit() {
        setLoading(true);
        setErr(null);
        setData(null);

        try {
            const res = await fetch("http://localhost:8000/vin", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ vin }),
            });

            if (!res.ok) {
                const text = await res.text();
                throw new Error(`HTTP ${res.status}: ${text}`);
            }

            const json = (await res.json()) as VinResponse;
            console.log("VIN response:", json);
            setData(json);
        } catch (e: any) {
            console.error(e);
            setErr(e.message ?? "Request failed");
        } finally {
            setLoading(false);
        }
    }

    return (
        <div style={{ maxWidth: 700, margin: "40px auto", fontFamily: "system-ui" }}>
            <h2>VIN Lookup</h2>

            <div style={{ display: "flex", gap: 8 }}>
                <input
                    value={vin}
                    onChange={(e) => setVin(e.target.value)}
                    placeholder="Enter VIN"
                    style={{ flex: 1, padding: 10 }}
                />
                <button onClick={submit} disabled={loading || !vin.trim()} style={{ padding: "10px 14px" }}>
                    {loading ? "Loading..." : "Decode"}
                </button>
            </div>

            {err && (
                <div style={{ marginTop: 16, color: "crimson" }}>
                    {err}
                </div>
            )}

            {data && (
                <div style={{ marginTop: 16 }}>
                    <div><b>VIN:</b> {data.vin}</div>
                    <div><b>Year:</b> {String(data.year ?? "")}</div>
                    <div><b>Make:</b> {data.make ?? ""}</div>
                    <div><b>Model:</b> {data.model ?? ""}</div>

                    <h3 style={{ marginTop: 16 }}>Full JSON</h3>
                    <pre
                        style={{
                            padding: 12,
                            background: "#111",
                            color: "#eee",
                            borderRadius: 8,
                            overflowX: "auto",
                        }}
                    >
            {JSON.stringify(data, null, 2)}
          </pre>
                </div>
            )}
        </div>
    );
}
