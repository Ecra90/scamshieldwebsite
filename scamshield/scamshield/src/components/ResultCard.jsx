function ResultCard({ result }) {
  return (
    <div className="result-card">
      <h2>Analysis Result</h2>

      <div className="score">
        Scam Probability: {result?.scam_score ?? "N/A"}%
      </div>

      <div className="risk">
        Risk Level: {result?.risk_level ?? "N/A"}
      </div>

      <h3>Reasons</h3>

      <ul>
        {Array.isArray(result?.reasons) && result.reasons.length > 0 ? (
          result.reasons.map((reason, index) => (
            <li key={index}>{reason}</li>
          ))
        ) : (
          <li>No reasons provided</li>
        )}
      </ul>
    </div>
  );
}

export default ResultCard;