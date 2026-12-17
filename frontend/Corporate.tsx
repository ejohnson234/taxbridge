import { useState } from "react";
import { NavLink } from "react-router-dom";
type MapText = Record<string, string>;
type Rule = {
  id: string;
  name: string;
  class: string;
  category: string | null;
  line: string | null;
  m1: string | null;
  conditions: string[];
  method: string;
  authority: string;
  version: string;
  verified: string;
  links?: string[];
  url: string;
};
type Source = {
  rule: string;
  confirmed: string[];
  evidence: string;
  related?: string;
  opening?: string;
  reversal?: string;
  assets?: Record<string, string | number>[];
};
type Filing = Record<string, string | number | boolean>;
export type Plan = {
  filing: Filing;
  confirmations: string[];
  sources: Record<string, Source>;
};
export type Assessment = {
  supported: boolean;
  reason: string;
  schedule: string;
};
export type Config = {
  facts: MapText;
  rules: Rule[];
  digest: string;
  example: Plan;
};
export type Result = {
  plan: Plan;
  assessment: Assessment;
  records: MapText[];
  assets: MapText[];
  roll: MapText[];
  labels: Record<string, MapText>;
  order: Record<string, string[]>;
  schedules: Record<string, MapText>;
  rules: Rule[];
  version: string;
  scope: MapText;
};
type Props = {
  page: number;
  config: Config;
  rows: {
    class: string;
    code: string;
    category: string;
    description: string;
    debit: string;
    credit: string;
  }[];
  digest: string;
  result?: Result;
  usd: (v: string) => string;
  assess: (f: Filing) => Promise<Assessment>;
  calculate: (plan: Plan) => Promise<void>;
};
const flags = {
  consolidated: "Consolidated group",
  exempt: "Tax-exempt organization",
  special_return: "Special return required",
  voluntary_m3: "Voluntary M-3",
  question13: "Schedule K question 13 • both measures under $250,000",
};
const assetFields = {
  identifier: "Asset ID",
  description: "Description",
  cost_account: "Asset account",
  accumulated_account: "Accumulated depreciation account",
  acquired: "Purchase date",
  service: "In service",
  cost: "Cost",
  basis: "Tax basis",
  use: "Business use %",
  life: "Book life in years",
  election: "§179 elected cost",
};
const toggle = (a: string[], k: string) =>
  a.includes(k) ? a.filter((v) => v !== k) : [...a, k];
function checks(
  options: MapText,
  values: string[],
  change: (v: string[]) => void,
) {
  return Object.entries(options).map(([k, v]) => (
    <label key={k} className="check">
      <input
        type="checkbox"
        checked={values.includes(k)}
        onChange={() => change(toggle(values, k))}
      />
      {v}
    </label>
  ));
}
function field(
  label: string,
  value: string,
  change: (v: string) => void,
  choices?: string[],
  type = "text",
) {
  if (choices)
    return (
      <label key={label}>
        {label}
        <select value={value} onChange={(e) => change(e.target.value)}>
          <option value="" disabled>
            Select…
          </option>
          {choices.map((c) => (
            <option key={c}>{c}</option>
          ))}
        </select>
      </label>
    );
  return (
    <label key={label}>
      {label}
      <input
        type={type}
        maxLength={300}
        value={value}
        onChange={(e) => change(e.target.value)}
      />
    </label>
  );
}
function Report({
  result: r,
  kind,
  usd,
}: {
  result: Result;
  kind: string;
  usd: Props["usd"];
}) {
  return (
    <div className="gridbox">
      <table>
        <thead>
          <tr>
            <th>Line</th>
            <th>Calculation and source support</th>
            <th className="money">Amount</th>
          </tr>
        </thead>
        <tbody>
          {r.order[kind].map((k) => {
            const linked = r.records.filter((a) =>
              kind === "m1"
                ? k === "1" || a.m1 === k
                : kind === "return"
                  ? a.line === k
                  : kind === "4562"
                    ? a.rule === "depreciation"
                    : false,
            );
            const title = r.labels[kind][k];
            return (
              <tr key={k}>
                <td>{k}</td>
                <td>
                  {linked.length ? (
                    <details>
                      <summary>{title}</summary>
                      {linked.map((a) => (
                        <p key={a.code}>
                          {a.code} · Row {a.row} · {a.source} · Book{" "}
                          {usd(a.book)} · Recognized {usd(a.recognized)}
                          <br />
                          {a.authority} · {a.evidence}
                        </p>
                      ))}
                    </details>
                  ) : (
                    title
                  )}
                </td>
                <td className="money">{usd(r.schedules[kind][k])}</td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
export function Corporate({
  page,
  config,
  rows,
  digest,
  result,
  usd,
  assess,
  calculate,
}: Props) {
  const [plan, set] = useState<Plan>(
    result?.plan ?? {
      filing: {
        year: 2025,
        period: "Calendar",
        entity: "Domestic C corporation",
      },
      confirmations: [],
      sources: {},
    },
  );
  const [assessment, show] = useState<Assessment | undefined>(
    result?.assessment,
  );
  const [error, report] = useState("");
  const [edited, mark] = useState(false);
  function update(p: Plan) {
    set(p);
    report("");
    show(undefined);
    mark(true);
  }
  function filing(k: string, v: string | boolean | number) {
    update({ ...plan, filing: { ...plan.filing, [k]: v } });
  }
  function source(code: string, v: Source) {
    update({ ...plan, sources: { ...plan.sources, [code]: v } });
  }
  const lines = rows.filter(
    (r) => !["Asset", "Liability", "Equity"].includes(r.class),
  );
  const f = plan.filing;
  const pageKind: MapText = { "10": "m1", "11": "return", "12": "tax" };
  const shown = pageKind[page];
  const details = page === 5 && result ? result.rules : config.rules;
  if (page === 5)
    return (
      <>
        <p>
          2025 US federal · Verified for the stated conditions only. Each
          version is saved with the calculation.
        </p>
        {details.map((r) => (
          <details className="paper" key={r.id}>
            <summary>
              {r.name} · {r.authority}
            </summary>
            <p>
              {r.version} · Verified {r.verified} ·{" "}
              {(r.links ?? [r.url]).map((url) => (
                <span key={url}>
                  <a href={url}>
                    {url
                      .split("/")
                      .at(-1)
                      ?.replace("?year=2024", " USC (2024)")
                      .replace("--2025.pdf", "")}
                  </a>{" "}
                </span>
              ))}
            </p>
            <p>
              {r.method} · 1120 {r.line || "excluded / supporting"} · M-1{" "}
              {r.m1 || "—"}
            </p>
            {r.conditions.map((v) => (
              <p key={v}>{v}</p>
            ))}
          </details>
        ))}
      </>
    );
  if (page < 7) return null;
  return (
    <>
      {edited && (
        <p className="warning">
          Unsaved facts. Reports and exports show the last saved run until
          computation succeeds.
        </p>
      )}
      {page === 7 && (
        <>
          <section>
            <h2>A-110 · Filing assessment</h2>
            {digest === config.digest && (
              <button
                type="button"
                onClick={() => update(structuredClone(config.example))}
              >
                Load synthetic facts and elections
              </button>
            )}
            <p>
              Use actual year-end assets and gross receipts from line 1a plus
              lines 4–10. Both amounts are checked against the ledger on
              submission.
            </p>
            <div className="inputs">
              {field("Entity", String(f.entity), (v) => filing("entity", v), [
                "Domestic C corporation",
                "S corporation",
                "Partnership",
                "Foreign corporation",
              ])}
              {field(
                "Year",
                String(f.year),
                (v) => filing("year", Number(v)),
                undefined,
                "number",
              )}
              {field("Period", String(f.period), (v) => filing("period", v), [
                "Calendar",
                "Fiscal",
                "Short year",
              ])}
              {field("Assets", String(f.assets ?? ""), (v) =>
                filing("assets", v),
              )}
              {field("Receipts", String(f.receipts ?? ""), (v) =>
                filing("receipts", v),
              )}
              {Object.entries(flags).map(([k, name]) =>
                field(
                  name,
                  f[k] === undefined ? "" : f[k] ? "Yes" : "No",
                  (v) => {
                    if (v) filing(k, v === "Yes");
                  },
                  ["Yes", "No"],
                ),
              )}
            </div>
            <button
              type="button"
              onClick={async () => {
                try {
                  report("");
                  show(await assess(f));
                } catch (e) {
                  report(String(e));
                }
              }}
            >
              Assess filing
            </button>
            {assessment && (
              <p>
                <b>{assessment.schedule}</b> · {assessment.reason}
              </p>
            )}
          </section>
          <section>
            <h2>Taxpayer confirmations</h2>
            <p>
              Confirm only documented facts. Unchecked items prevent
              computation.
            </p>
            {checks(result?.scope ?? config.facts, plan.confirmations, (v) =>
              update({ ...plan, confirmations: v }),
            )}
          </section>
          <NavLink to="/8">Continue to automatic rules →</NavLink>
        </>
      )}
      {(page === 8 || page === 9) && (
        <>
          <p>
            {page === 8
              ? "Assign a rule for every financial source. Complete asset records under Fixed assets."
              : "Use one cost and one accumulated depreciation account per new asset. Enter elections explicitly, including zero. Only January 20 through September 30 purchases in service by September 30 are supported."}
          </p>
          {page === 9 && !lines.some((r) => r.category === "Depreciation") && (
            <p>No depreciation candidates mapped.</p>
          )}
          {lines
            .filter((r) => page === 8 || r.category === "Depreciation")
            .map((row) => {
              const code = row.code;
              const src = plan.sources[code] ?? {
                rule: "",
                confirmed: [],
                evidence: "",
              };
              const opt = details.filter(
                (r) => r.category === row.category && r.class === row.class,
              );
              const rule = opt.find((r) => r.id === src.rule);
              const patch = (v: Partial<Source>) =>
                source(code, { ...src, ...v });
              const assets = src.assets ?? [];
              return (
                <details key={code} className="paper" open={page === 9}>
                  <summary>
                    {code} · {row.description} ·{" "}
                    {rule?.name || "Needs classification"}
                  </summary>
                  <p>
                    {row.class} / {row.category} · Debit {usd(row.debit)} ·
                    Credit {usd(row.credit)}
                  </p>
                  {opt.length === 0 ? (
                    <p>
                      Review account mapping. This class or category is outside
                      the available rules.
                    </p>
                  ) : (
                    <label>
                      Tax treatment {code}
                      <select
                        value={src.rule}
                        onChange={(e) =>
                          source(code, {
                            rule: e.target.value,
                            confirmed: [],
                            evidence: "",
                          })
                        }
                      >
                        <option value="">Select a supported treatment</option>
                        {opt.map((r) => (
                          <option key={r.id} value={r.id}>
                            {r.name} · {r.line || "Excluded"}
                          </option>
                        ))}
                      </select>
                    </label>
                  )}
                  {rule && (
                    <>
                      <p>
                        {rule.authority} · {rule.method}
                      </p>
                      {field("Evidence " + code, src.evidence, (v) =>
                        patch({ evidence: v }),
                      )}
                      {checks(
                        Object.fromEntries(rule.conditions.map((c) => [c, c])),
                        src.confirmed,
                        (v) => patch({ confirmed: v }),
                      )}
                      {["prepaid", "reserve", "accrued"].includes(src.rule) &&
                        field(
                          "Related balance account",
                          src.related ?? "",
                          (v) => patch({ related: v }),
                        )}
                      {src.rule === "writeoff" &&
                        field(
                          "Opening reserved debt basis",
                          src.opening ?? "",
                          (v) => patch({ opening: v }),
                        )}
                      {[
                        "prepaid",
                        "reserve",
                        "accrued",
                        "writeoff",
                        "depreciation",
                      ].includes(src.rule) &&
                        field("Reversal support", src.reversal ?? "", (v) =>
                          patch({ reversal: v }),
                        )}
                      {src.rule === "depreciation" && (
                        <>
                          {assets.map((a, i) => {
                            function setAsset(k: string, v: string) {
                              patch({
                                assets: assets.map((old, j) =>
                                  i === j
                                    ? {
                                        ...old,
                                        [k]: k === "life" ? Number(v) : v,
                                      }
                                    : old,
                                ),
                              });
                            }
                            return (
                              <section key={code + "-asset-" + String(i)}>
                                <h2>Asset {i + 1}</h2>
                                <div className="inputs">
                                  {Object.entries(assetFields).map(
                                    ([k, label]) =>
                                      field(
                                        label,
                                        String(a[k] ?? ""),
                                        (v) => setAsset(k, v),
                                        undefined,
                                        ["acquired", "service"].includes(k)
                                          ? "date"
                                          : "text",
                                      ),
                                  )}
                                  {field(
                                    "Property class",
                                    String(a.property ?? ""),
                                    (v) => setAsset("property", v),
                                    ["Computer", "Office furniture"],
                                  )}
                                  {field(
                                    "Special allowance",
                                    String(a.bonus ?? ""),
                                    (v) => setAsset("bonus", v),
                                    ["100%", "40% transition", "Elect out"],
                                  )}
                                </div>
                                <button
                                  type="button"
                                  onClick={() =>
                                    patch({
                                      assets: assets.filter((_, j) => j !== i),
                                    })
                                  }
                                >
                                  Remove asset
                                </button>
                              </section>
                            );
                          })}
                          <button
                            type="button"
                            onClick={() => patch({ assets: [...assets, {}] })}
                          >
                            Add asset
                          </button>
                        </>
                      )}
                    </>
                  )}
                </details>
              );
            })}
          <div className="bar">
            <NavLink to="/7">Review filing facts</NavLink>
            <button
              type="button"
              onClick={async () => {
                try {
                  report("");
                  await calculate(plan);
                } catch (e) {
                  report(String(e));
                }
              }}
            >
              Compute 2025 return
            </button>
          </div>
        </>
      )}
      {error && (
        <p role="alert" className="warning">
          {error}
        </p>
      )}
      {!result && page >= 10 && (
        <p>
          No saved corporate return.{" "}
          <NavLink to="/7">Establish taxpayer eligibility</NavLink> and complete
          the automatic rules.
        </p>
      )}
      {result && (
        <>
          {shown && (
            <>
              <p>
                {result.version} · {result.assessment.reason}
              </p>
              <Report result={result} kind={shown} usd={usd} />
              {page === 10 && (
                <p>
                  Line 10 equals Form 1120 line 28 before NOL and special
                  deductions.
                </p>
              )}
              {page === 12 && (
                <p>
                  Regular tax only. CAMT, special regimes, credits and total
                  liability have not been computed.
                </p>
              )}
            </>
          )}
          {page === 9 && (
            <>
              <h2>Saved asset schedule · first year</h2>
              {result.assets.map((a) => (
                <section key={a.identifier}>
                  <h2>
                    {a.identifier} · {a.description}
                  </h2>
                  <p>
                    {a.period} years · {a.method} · {a.bonus} · Service{" "}
                    {a.service}
                  </p>
                  <p>
                    §179 {usd(a.election)} + bonus {usd(a.special)} + MACRS{" "}
                    {usd(a.regular)} = {usd(a.tax)}
                  </p>
                  <p>
                    Accumulated book {usd(a.book)} · Carrying{" "}
                    {usd(a.book_carrying)} · Remaining tax basis{" "}
                    {usd(a.remaining)}
                  </p>
                </section>
              ))}
              <Report result={result} kind="4562" usd={usd} />
            </>
          )}
          {page === 13 && (
            <>
              <h2>C-130 · Signed difference rollforward</h2>
              {result.roll.map((a) => (
                <section key={a.code + "-" + a.source}>
                  <h2>
                    {a.code} · {a.source}
                  </h2>
                  <p>
                    Opening {usd(a.opening)} · Origination {usd(a.origination)}{" "}
                    · Reversal {usd(a.reversal)} · Closing {usd(a.closing)}
                  </p>
                  <p>
                    Book carrying {usd(a.carrying)} · Tax basis {usd(a.basis)} ·{" "}
                    {a.expected}
                  </p>
                </section>
              ))}
            </>
          )}
        </>
      )}
    </>
  );
}
