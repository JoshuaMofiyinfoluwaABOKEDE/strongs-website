import "server-only";
import { Marked } from "marked";

const escape = (s: string) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]!);

/** Pictures may come from this site (/courses/...) or a full web address. */
const IMAGE = /^(https?:\/\/|\/(?!\/))/i;

/**
 * Lesson text is written in Markdown in the admin area. Raw HTML is shown as text,
 * and only http(s) and mailto links are allowed, so a lesson can never run scripts.
 */
const md = new Marked({
  gfm: true,
  breaks: false,
  renderer: {
    html({ text }) {
      return escape(text);
    },
    link({ href, title, tokens }) {
      const label = this.parser.parseInline(tokens);
      if (!/^(https?:|mailto:|\/)/i.test(href)) return label;
      const external = /^https?:/i.test(href);
      return `<a href="${escape(href)}"${title ? ` title="${escape(title)}"` : ""}${external ? ' target="_blank" rel="noopener"' : ""}>${label}</a>`;
    },
    image({ href, text }) {
      if (!IMAGE.test(href)) return escape(text);
      return `<img src="${escape(href)}" alt="${escape(text)}" loading="lazy" />`;
    },
    // A picture alone on its line becomes a figure. Its title, in quotes after the address, is the caption.
    paragraph({ tokens }) {
      const only = tokens.length === 1 && tokens[0].type === "image" ? tokens[0] : null;
      if (only && IMAGE.test(only.href)) {
        const img = this.parser.parseInline(tokens);
        const cap = only.title ? `<figcaption>${escape(only.title)}</figcaption>` : "";
        return `<figure><a href="${escape(only.href)}" target="_blank" rel="noopener" title="Open the picture larger">${img}</a>${cap}</figure>\n`;
      }
      return `<p>${this.parser.parseInline(tokens)}</p>\n`;
    },
  },
});

/**
 * Hidden answers, so a learner tries first:
 *   :::answers Check your answers
 *   Markdown...
 *   :::
 */
md.use({
  extensions: [
    {
      name: "answers",
      level: "block",
      start: (src: string) => src.match(/^:::answers/m)?.index,
      tokenizer(src: string) {
        const m = src.match(/^:::answers[ \t]*([^\n]*)\n([\s\S]*?)\n:::[ \t]*(?:\n|$)/);
        if (!m) return undefined;
        return { type: "answers", raw: m[0], label: m[1].trim() || "Check your answers", tokens: this.lexer.blockTokens(m[2], []) };
      },
      renderer(token) {
        return `<details class="answers"><summary>${escape(token.label)}</summary><div>${this.parser.parse(token.tokens ?? [])}</div></details>\n`;
      },
    },
  ],
});

export function renderMarkdown(src: string): string {
  // Inside a quotation every new line is meant (Before, After, Headline...), so keep it as a line break
  // (whether or not the writer ended it with a backslash).
  const text = (src || "").replace(/^(> ?[^\s>|].*?)\\? *$(?=\n> ?[^\s>|])/gm, "$1  ");
  return md.parse(text, { async: false }) as string;
}
