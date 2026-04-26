import subprocess

css_addition = """

/* ═══════════════════════════════════════════════════════
   NEW COMPONENTS — synthesis, drill-down, Q&A
   ═══════════════════════════════════════════════════════ */

/* Synthesis card */
.synth-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 28px 32px;
    margin-bottom: 24px;
    max-width: var(--content-max);
}
.synth-text {
    font-size: 17px;
    line-height: 1.95;
    color: var(--text);
    margin-bottom: 20px;
}
.synth-text strong { color: var(--text); }

/* Key points list */
.key-pts {
    list-style: none;
    padding: 0;
    margin: 0;
    border-top: 1px solid var(--border-dim);
    padding-top: 14px;
}
.key-pts li {
    padding: 9px 0 9    padding: 9pxition: relativ    padding: 9px: 1    padding: 9e-heig    padding: 9px 0 9    padding: 9pxition: relativ    padding: 9px: 1    padding: 9e-heig    padding: 9px 0 9    padding: 9pxition: relativ    padding: 9px: 1    paddii:    padding: 9px 0 9    padding: 9pxition: rel ab    padding: 9px 0 9    padding: 9pxition: relativ    padding: 9px: 1    padding: 9e-heig    padding: 9px 0 9    padding: 9pxition: relativ    padding: 9px: 1    padding:/* Pull quote */
.pull-q.pull-q.pulbac.pull-q.pull-q.pulbac.pull-  .pull-q.pull-q.pulbac.pull-q.pull-qim);
    padding: 18px 24px;
    margin: 0 0 28px;
    font-style: italic;
    font-s    font-s    font-s    font-s   t-mu    font-s  ne-height: 1.9;
    bor    bor    bor    borad    bor    bodius) 0;
                      ontent-                      ontent-      uote em {  olor: var(--text); f         : normal; }
.pull-quote .pull-quote .pplay: block;
                                            
                         );
             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:             p:            n-             p:             p:             p:             p:           text-muted); }
.qa-.qa-.qa-.qa-.qa-: var(--.qa-.qa-.qa-.qaem { color: var(--text-muted); .qa-.qa-.qa-.qa-.qa-: var(--.qa-.qa-.qa-.qaem { color: var(--text-mutewn {
.qa-.qa-.qa-.qa-.qa-: var(--.qa-.qa-.qa-.qaem { cor-.qa-.qa-.qa-.qa-.qa-: var(--.qa-.qa-.qa-.qaem { cor-.qa-.qa-.qa-.qa-.qa-: var(--.qa-.qa-.qa-.qaem { cor-.qa-.max);
}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}  list-style: none;
    padding: 11px 18px;
    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu   en    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    c p    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    t-size    cu    cu    cu    cu    tor    cu    cu    cu    cu    t-size    cu    cu    cu y li:last-child { border-bottom: none; }
.drill-body li::before { content: '\\2022'; position: absolute; left: 2px; color: var(--text-dim); }
.drill-body strong { color: var(--text); }
.drill-body em { color: var(--text-muted); }
.drill-body blockquote {
    border-left: 2px solid var(--border);
    padding-left: 14px;
    margin: 10px 0;
    color: var(--text-dim);
    font-style: italic;
    font-size: 13px;
    line-height: 1.75;
}

/* Responsive */
@media (max-width: 820px) {
    .qa-grid { grid-template-columns: 1fr; }
    .synth-card { padding: 20px 20px; }
    .synth-text { font-size: 15.5px; }
}
"""

with open('/Users/patrickatwater/Documents/Revelation Review/style.css', 'a') as f:
    f.write(css_addition)

result = subprocess.run(['wc', '-l', '/Users/patrickatwater/Documents/Revelation Review/style.css'], capture_output=True, text=True)
print("CSS line count:", result.stdout.strip())
print("Done.")
