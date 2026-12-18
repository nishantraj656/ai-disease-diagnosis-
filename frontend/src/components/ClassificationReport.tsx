
import { useEffect, useState } from "react";
import { getClassificationReport } from "../services/api";

interface Props {
  model: string;
  title: string;
}

export default function ClassificationReport({ model, title }: Props) {
  const [report, setReport] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    setLoading(true);
    setError("");
    setReport("");

    getClassificationReport(model)
      .then(setReport)
      .catch(() => setError("Unable to load classification report."))
      .finally(() => setLoading(false));
  }, [model]);

  return (
    <section className="content-card classification-report">
      <h3>{title} — Classification Report</h3>

      {loading && <p>Loading report...</p>}
      {error && <p className="error-message">{error}</p>}

      {!loading && !error && (
        <pre>{report}</pre>
      )}
    </section>
  );
}
