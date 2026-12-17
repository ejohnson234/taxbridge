import { Corporate, type Config, type Result } from "./Corporate";
import type React from "react";
import { useState } from "react";
import { createRoot } from "react-dom/client";
import {
  HashRouter,
  NavLink,
  useLocation,
  useNavigate,
} from "react-router-dom";
import {
  QueryClient,
  QueryClientProvider,
  useQuery,
} from "@tanstack/react-query";
import "./style.css";
const base =
  (import.meta.env.VITE_API_BASE_URL || "/api").replace(/\/$/, "") + "/v1";
const client = new QueryClient({
  defaultOptions: { queries: { retry: false } },
});
async function request<T>(path: string, body?: object): Promise<T> {
  const form = body instanceof FormData;
  const res = await fetch(
    base + path,
    body
      ? {
          method: "POST",
          headers: {
            "X-TaxBridge": "1",
            ...(form ? {} : { "Content-Type": "application/json" }),
          },
          body: form ? body : JSON.stringify(body),
        }
      : {},
  );
  if (!res.ok) {
    const detail = (await res.json().catch(() => ({}))).detail;
    throw Error(
      Array.isArray(detail)
        ? detail.map((e) => e.loc.join(".") + " " + e.msg).join(", ")
        : detail || "Request failed. Check the API.",
    );
  }
  return res.json();
}
type Profile = {
  name: string;
  id: number;
  reference: string;
  facts: string;
  scope: string;
};
type Row = {
  code: string;
  description: string;
  class: string;
  category: string;
  options: string[];
  reason: string;
  version: number;
  debit: string;
  credit: string;
  row: number;
  source: string;
};
type Entry = Record<string, string>;
type Run = {
  corporate?: Result;
  revision: number;
  profile: Profile;
  rows: Row[];
  entries: Record<string, Entry>;
  totals: Entry;
  mapped: number;
  issues: string[];
  limitations: string[];
  filename: string;
  digest: string;
  status: string;
  time: string;
  batch: number;
};
type Workspace = {
  profile: Profile;
  state: Run | null;
  recognition: { income: string; expenses: string; result: string } | null;
  history: { id: number; event: string; created: string; batch: number }[];
};
const pages = [
  "Overview",
  "Trial balance",
  "Account mapping",
  "Adjustments",
  "M-1 preparation",
  "Rule library",
  "History & export",
  "Taxpayer eligibility",
  "Automatic rules",
  "Fixed assets",
  "Schedule M-1",
  "Form 1120",
  "Federal tax",
  "Timing rollforward",
  "Permanent differences",
];
function usd(value: string) {
  const [whole, fraction] = value.replace("-", "").split(".");
  const formatted =
    "$" + BigInt(whole).toLocaleString("en-US") + "." + fraction;
  return value.startsWith("-") ? "(" + formatted + ")" : formatted;
}
function Grid({
  headers,
  children,
}: {
  headers: string[];
  children: React.ReactNode;
}) {
  return (
    <div className="gridbox">
      <table>
        <thead>
          <tr>
            {headers.map((h) => (
              <th key={h}>{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>{children}</tbody>
      </table>
    </div>
  );
}
function Field({ label, name }: { label: string; name: string }) {
  return (
    <label>
      {label}
      <input name={name} required maxLength={300} />
    </label>
  );
}
function App() {
  const [selection, set] = useState(0),
    [rid, view] = useState(0),
    [message, notify] = useState(""),
    [busy, wait] = useState(false);
  const [filter, search] = useState(""),
    [missing, only] = useState(false);
  const page = Number(useLocation().pathname.slice(1)) || 0,
    go = useNavigate();
  const list = useQuery({
    queryKey: ["list"],
    queryFn: () => request<Profile[]>("/engagements"),
  });
  const requested = new URLSearchParams(window.location.search).get(
    "engagement",
  );
  const eid =
      selection ||
      list.data?.find((p) => p.reference === requested)?.id ||
      list.data?.[0]?.id ||
      0,
    path = "/engagements/" + eid;
  const work = useQuery({
    queryKey: ["work", eid, rid],
    queryFn: () => request<Workspace>(path + (rid ? "?rid=" + rid : "")),
    enabled: !!eid,
  });
  const rules = useQuery({
    queryKey: ["rules"],
    queryFn: () => request<Config>("/corporate"),
  });
  const w = work.data,
    s = w?.state,
    p = s?.profile || w?.profile,
    t = s?.totals;
  const entries = Object.values(s?.entries || {});
  const candidates =
    s?.rows.filter(
      (r) =>
        r.category &&
        !["Ordinary", "Balance sheet"].includes(r.category) &&
        !s.entries[r.code],
    ) || [];
  function pick(id: number) {
    set(id);
    view(0);
    go("/0");
    notify("");
    search("");
    only(false);
  }
  function submit(action: string, code?: string) {
    return async (e: React.FormEvent<HTMLFormElement>) => {
      e.preventDefault();
      const form = e.currentTarget,
        data = new FormData(form),
        fields = Object.fromEntries(data);
      wait(true);
      notify("");
      try {
        if (action === "new") {
          const created = await request<{ id: number }>("/engagements", fields);
          pick(created.id);
        } else if (action === "imports")
          await request(path + "/imports?revision=" + (s?.revision || 0), data);
        else
          await request(path + "/" + action, {
            ...fields,
            ...(code ? { code } : {}),
            revision: s?.revision,
          });
        form.reset();
        await client.invalidateQueries();
        notify("Saved • " + action);
      } catch (err) {
        notify(String(err));
      } finally {
        wait(false);
      }
    };
  }
  const download = s && (
    <a className="button" href={base + path + "/export/" + s.revision}>
      ↓ Export Excel
    </a>
  );
  const ledger = (mapping: boolean) =>
    s && (
      <>
        <div className="bar">
          <input
            aria-label="Search accounts"
            placeholder="Search account or code"
            value={filter}
            onChange={(e) => search(e.target.value)}
          />
          <label>
            <input
              type="checkbox"
              checked={missing}
              onChange={(e) => only(e.target.checked)}
            />{" "}
            Unmapped only
          </label>
          <b>
            {s.mapped} / {s.rows.length} mapped
          </b>
        </div>
        <Grid
          headers={
            mapping
              ? ["Source", "Account", "Mapping • rationale", "Assign category"]
              : ["Row", "Account", "Class", "Source", "Debit", "Credit"]
          }
        >
          {s.rows
            .filter(
              (r) =>
                (!missing || !r.category) &&
                (r.code + " " + r.description)
                  .toLowerCase()
                  .includes(filter.toLowerCase()),
            )
            .map((r) => (
              <tr key={r.code}>
                <td>{r.row}</td>
                <td>
                  <b>{r.code}</b> {r.description}
                </td>
                {mapping ? (
                  <>
                    <td>
                      {r.class} → {r.category || "Unmapped"} · v{r.version}
                      <br />
                      {r.reason}
                    </td>
                    <td>
                      <form onSubmit={submit("mapping", r.code)}>
                        <select
                          aria-label={"Category " + r.code}
                          name="category"
                          defaultValue={r.category}
                          required
                        >
                          <option value="">Choose</option>
                          {r.options.map((o) => (
                            <option key={o}>{o}</option>
                          ))}
                        </select>
                        <input
                          aria-label={"Reason " + r.code}
                          name="reason"
                          required
                          placeholder="Reason"
                        />
                        <button type="submit">Save</button>
                      </form>
                    </td>
                  </>
                ) : (
                  <>
                    <td>{r.class}</td>
                    <td>{r.source}</td>
                    <td className="money">{usd(r.debit)}</td>
                    <td className="money">{usd(r.credit)}</td>
                  </>
                )}
              </tr>
            ))}
          {!mapping && (
            <tr>
              <td colSpan={4}>Full ledger totals</td>
              <td className="money">{usd(s.totals.debits)}</td>
              <td className="money">{usd(s.totals.credits)}</td>
            </tr>
          )}
        </Grid>
      </>
    );
  return (
    <div className="shell">
      <aside>
        <strong>◩ TaxBridge</strong>
        <small>WORKPAPERS · FY 2025</small>
        {pages.map((name, i) => (
          <NavLink key={name} to={"/" + i} onClick={() => notify("")}>
            {name}
          </NavLink>
        ))}
        <small>
          LOCAL DEMO
          <br />
          Synthetic data only
        </small>
      </aside>
      <main>
        <header>
          <select
            aria-label="Engagement"
            value={eid}
            onChange={(e) => pick(+e.target.value)}
          >
            {list.data?.map((x) => (
              <option key={x.id} value={x.id}>
                {x.reference} · {x.name}
              </option>
            ))}
          </select>
          {download}
        </header>
        <div className="bar">
          <h1>{pages[page]}</h1>
          <span className="badge">
            Draft · {s?.status || "Awaiting import"}
          </span>
        </div>
        {rid !== 0 && (
          <button type="button" onClick={() => view(0)}>
            Historical run #{rid} · Return to current
          </button>
        )}
        <div role="status">
          {work.error?.message || list.error?.message || message}
        </div>
        {s && (
          <p className="warning">
            {s.corporate
              ? "2025 regular tax draft • review required."
              : "Manual draft. Use Taxpayer eligibility to begin the corporate workflow."}{" "}
            {s.issues.length} open data issues. No approval or filing.
          </p>
        )}
        <fieldset key={eid + "-" + s?.revision} disabled={busy || !!rid}>
          {page === 0 && (
            <>
              {s && t && (
                <>
                  <section className="metrics">
                    {[
                      ["Net book income", "net"],
                      ["Permanent", "permanent"],
                      ["Temporary", "temporary"],
                      ["Draft bridge", "bridge"],
                    ].map(([label, k]) => (
                      <div key={k}>
                        {label}
                        <strong>{usd(t[k])}</strong>
                      </div>
                    ))}
                  </section>
                  <section>
                    <h2>Preparation summary</h2>
                    {s.corporate ? (
                      <p>
                        Form 1120 line 28 ·{" "}
                        {usd(s.corporate.schedules.return["28"])} · Regular
                        federal tax{" "}
                        <b>{usd(s.corporate.schedules.tax.regular)}</b>
                      </p>
                    ) : (
                      <p>
                        Select HR-2025 for a calculated example or import the
                        corporate CSV in a new engagement.
                      </p>
                    )}
                    <p>
                      {s.mapped} of {s.rows.length} mapped · {entries.length}{" "}
                      {s.corporate ? "automated" : "manual"} adjustments ·{" "}
                      {usd(t.positive)} increases · {usd(t.negative)} decreases
                    </p>
                    {s.issues.map((x) => (
                      <p key={x}>{x}</p>
                    ))}
                  </section>
                </>
              )}
              {p && (
                <section>
                  <h2>A-110 · Taxpayer assumptions</h2>
                  <p>{p.scope}</p>
                  <p>{p.facts}</p>
                  {s && (
                    <details>
                      <summary>
                        Revise facts · clears working adjustments
                      </summary>
                      <form onSubmit={submit("facts")}>
                        <Field name="facts" label="Updated facts" />
                        <button type="submit">Revise and clear</button>
                      </form>
                    </details>
                  )}
                </section>
              )}
              <section>
                <h2>New engagement</h2>
                <p>
                  Standalone domestic C corporation · Calendar 2025 · Federal ·
                  US GAAP · Accrual books and tax. Reuse an exact company name
                  for another engagement.
                </p>
                <form onSubmit={submit("new")}>
                  <Field label="Company" name="name" />
                  <Field label="Unique reference" name="reference" />
                  <Field label="Taxpayer facts" name="facts" />
                  <button type="submit">Create engagement</button>
                </form>
              </section>
            </>
          )}
          {page === 1 && p && (
            <>
              <section>
                <h2>B-100 · Adjusted trial balance</h2>
                <p>
                  Use the template for this company and FY 2025. Max 2 MB, 2,000
                  rows. Each new import starts a fresh working version.
                </p>
                <form onSubmit={submit("imports")}>
                  <input
                    aria-label="Trial balance"
                    type="file"
                    name="file"
                    required
                    accept=".csv,.xlsx"
                  />
                  <button type="submit">Import</button>
                  <a href={base + "/samples/corporate/csv"}>Corporate CSV</a>
                  <a href={base + "/samples/csv"}>Sample CSV</a>
                  <a href={base + "/samples/xlsx"}>Sample Excel</a>
                </form>
                {s && (
                  <p>
                    Balanced · {s.filename} · Import {s.batch} · SHA-256{" "}
                    {s.digest}
                  </p>
                )}
              </section>
              {ledger(false)}
            </>
          )}
          {p && !s && page !== 5 && (
            <NavLink to="/1">Import a trial balance to begin →</NavLink>
          )}
          {page === 2 && s && (
            <>
              <p>
                B-120 · Saving a mapping removes any existing allocation for
                that account. For a corporate run, all automated schedules reset
                and must be recomputed.
              </p>
              {ledger(true)}
            </>
          )}
          {page === 3 && s && !s.corporate && (
            <section>
              <h2>C-100 · Manual recognition</h2>
              <p>
                One full allocation per source. Enter the assumed tax amount in
                USD, not the difference. Only temporary differences require
                timing and reversal support.
              </p>
              {candidates.length ? (
                <form onSubmit={submit("adjustments")}>
                  <label>
                    Source
                    <select name="code">
                      {candidates.map((r) => (
                        <option key={r.code} value={r.code}>
                          {r.code} {r.description} · Dr {r.debit} Cr {r.credit}
                        </option>
                      ))}
                    </select>
                  </label>
                  <Field label="Tax amount" name="tax" />
                  <label>
                    Classification
                    <select name="kind">
                      <option>Permanent</option>
                      <option>Temporary</option>
                    </select>
                  </label>
                  <Field label="Supporting facts" name="facts" />
                  <Field label="Rationale" name="basis" />
                  <label>
                    Timing
                    <select name="timing">
                      <option>N/A</option>
                      <option>Origination</option>
                      <option>Reversal</option>
                    </select>
                  </label>
                  <label>
                    Reversal basis
                    <input name="reversal" maxLength={300} />
                  </label>
                  <button type="submit">Record adjustment</button>
                </form>
              ) : (
                <p>
                  No open mapped candidates. Use account mapping to designate a
                  source.
                </p>
              )}
            </section>
          )}
          {(page === 3 || page === 4 || page === 14) && s && t && (
            <>
              {page === 4 && (
                <>
                  <section>
                    <h2>F-100 · Draft bridge • USD</h2>
                    <p>
                      {s.time} · {s.limitations.join(" · ")}
                    </p>
                    {s.issues.map((x) => (
                      <p key={x}>{x}</p>
                    ))}
                  </section>
                  <Grid headers={["Component", "Amount"]}>
                    {[
                      ["Book income", "net"],
                      ["Increases", "positive"],
                      ["Decreases", "negative"],
                      ["Known bridge income", "bridge"],
                    ].map(([label, k]) => (
                      <tr key={k}>
                        <td>{label}</td>
                        <td className="money">{usd(t[k])}</td>
                      </tr>
                    ))}
                  </Grid>
                  <section>
                    <h2>Ledger recognition check</h2>
                    {w?.recognition ? (
                      <p>
                        Recognized income {usd(w.recognition.income)} less
                        expenses {usd(w.recognition.expenses)} equals{" "}
                        {usd(w.recognition.result)}. Matches the draft using
                        saved recognition inputs.
                      </p>
                    ) : (
                      <p>
                        Pending until all mappings and recognition inputs are
                        complete.
                      </p>
                    )}
                  </section>
                  <details>
                    <summary>Book income sources · B-100</summary>
                    {ledger(false)}
                  </details>
                </>
              )}
              <h2>Supporting adjustments</h2>
              <Grid
                headers={[
                  "Source and assumptions",
                  "Type",
                  "Book",
                  "Tax",
                  "Signed change",
                  "Review",
                ]}
              >
                {entries
                  .filter((a) => page !== 14 || a.kind === "Permanent")
                  .map((a) => (
                    <tr key={a.code}>
                      <td>
                        <details>
                          <summary>
                            {a.code} · {a.category}
                          </summary>
                          Row {a.row} ·{" "}
                          {s.rows.find((r) => r.code === a.code)?.source} ·{" "}
                          {a.origin} · {a.method}
                          <br />
                          {a.facts} · {a.basis} · {a.timing} {a.reversal}
                        </details>
                      </td>
                      <td>{a.kind}</td>
                      {["book", "tax", "delta"].map((k) => (
                        <td className="money" key={k}>
                          {usd(a[k])}
                        </td>
                      ))}
                      <td>
                        {a.status}
                        {page === 3 && !s.corporate && (
                          <form onSubmit={submit("remove", a.code)}>
                            <button type="submit">Remove</button>
                          </form>
                        )}
                      </td>
                    </tr>
                  ))}
              </Grid>
            </>
          )}
          {rules.error?.message}
          {rules.data && (s || page === 5) && (
            <Corporate
              page={page}
              config={rules.data}
              rows={s?.rows ?? []}
              digest={s?.digest ?? ""}
              result={s?.corporate}
              usd={usd}
              assess={(f) => request("/eligibility", f)}
              calculate={async (plan) => {
                wait(true);
                try {
                  await request(path + "/corporate", {
                    plan,
                    revision: s?.revision,
                  });
                  await client.invalidateQueries({ queryKey: ["work", eid] });
                  notify("Saved • 2025 corporate calculation");
                  go("/12");
                } finally {
                  wait(false);
                }
              }}
            />
          )}
        </fieldset>
        {page === 6 && w && (
          <Grid headers={["Run", "Import", "Event", "Time", "Snapshot"]}>
            {w.history.map((h) => (
              <tr key={h.id}>
                <td>#{h.id}</td>
                <td>{h.batch}</td>
                <td>{h.event}</td>
                <td>{new Date(h.created).toLocaleString()}</td>
                <td>
                  <button
                    type="button"
                    onClick={() => {
                      view(h.id);
                      go("/4");
                    }}
                  >
                    Inspect
                  </button>{" "}
                  <a href={base + path + "/export/" + h.id}>Excel</a>
                </td>
              </tr>
            ))}
          </Grid>
        )}
      </main>
    </div>
  );
}
const root = document.getElementById("root");
if (!root) throw Error("Missing root");
createRoot(root).render(
  <QueryClientProvider client={client}>
    <HashRouter>
      <App />
    </HashRouter>
  </QueryClientProvider>,
);
