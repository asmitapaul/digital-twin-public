"""Styling constants for the digital twin Gradio app."""

GOLD = "#ecad0a"
BLUE = "#209dd7"
PURPLE = "#753991"

EXAMPLES = [
    "Tell me about your background and experience.",
    "What kinds of projects have you worked on?",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]


CSS = """\
/* =================================
   1. COLOR THEME
================================= */

:root {
    --twin-gold: #ecad0a;
    --twin-blue: #209dd7;
    --twin-purple: #753991;

    --twin-bg: #0d0d10;
    --twin-surface: #16161b;
    --twin-surface-2: #222229;

    --twin-border: #35353f;
    --twin-text: #ffffff;
    --twin-muted: #c5c5ce;
}

/* =================================
   2. FULL-SCREEN PAGE
================================= */

html, body, gradio-app {
    min-height: 100%;
    background: var(--twin-bg) !important;
}

.gradio-container {
    background: var(--twin-bg) !important;
    color: var(--twin-text) !important;
    font-family: 'Inter', sans-serif !important;

    width: 100% !important;
    max-width: 100% !important;
    min-height: 100vh !important;

    margin: 0 !important;
    padding: 28px 5% !important;
}

/* =================================
   3. TITLE
================================= */

h1 {
    color: #ffffff !important;
    font-size: 30px !important;
    font-weight: 700 !important;
    border-left: 3px solid var(--twin-gold);
    padding-left: 12px !important;
    margin-bottom: 8px !important;
}

/* =================================
   4. DESCRIPTION
================================= */

.gradio-container p {
    color: #d6d6df !important;
}

/* =================================
   5. CHATBOT WINDOW
================================= */

.chatbot {
    background: var(--twin-surface) !important;
    border: 1px solid var(--twin-border) !important;
    border-radius: 0 !important;

    width: 100% !important;
    min-height: 75vh !important;
}


/* =================================
   6. ASSISTANT RESPONSES
================================= */

.bot-row .message {
    background: var(--twin-surface-2) !important;
    color: #f5f5f7 !important;
    border-left: 3px solid var(--twin-purple) !important;
    border-radius: 0 !important;

    text-align: left !important;
    margin-left: auto !important;
}

/* Force consistent text color across ALL nested elements */
.bot-row .message,
.bot-row .message *,
.bot-row .message *::before,
.bot-row .message *::after {
    color: #f5f5f7 !important;
    -webkit-text-fill-color: #f5f5f7 !important;
}

/* Maintain left alignment */
.bot-row .message * {
    text-align: left !important;
}

/* Ensure lists and bullets are also visible */
.bot-row .message li::marker {
    color: #f5f5f7 !important;
}

/* Ensure code blocks remain readable */
.bot-row .message pre,
.bot-row .message pre *,
.bot-row .message code,
.bot-row .message code * {
    color: #f5f5f7 !important;
    -webkit-text-fill-color: #f5f5f7 !important;
}


/* =================================
   7. USER MESSAGES
================================= */

.user-row .message {
    background: #173044 !important;
    color: #ffffff !important;
    border-left: 3px solid var(--twin-blue) !important;
    border-radius: 0 !important;

    text-align: left !important;
    margin-right: auto !important;
}

.user-row .message p,
.user-row .message li,
.user-row .message span {
    color: #f5f5f7 !important;
    text-align: left !important;
}

/* =================================
   8. INPUT BOX
================================= */

textarea,
input {
    background: var(--twin-surface) !important;
    color: #ffffff !important;
    border: 1px solid var(--twin-border) !important;
    border-radius: 0 !important;
    font-size: 14px !important;
}

textarea::placeholder {
    color: #ffffff !important;
}

textarea:focus,
input:focus {
    border-color: var(--twin-gold) !important;
    box-shadow: 0 0 0 1px var(--twin-gold) !important;
}

/* =================================
   9. SUBMIT BUTTON
================================= */

button.primary {
    background: var(--twin-gold) !important;
    color: #111111 !important;
    border: 1px solid var(--twin-gold) !important;
    border-radius: 0 !important;
}

button.primary:hover {
    background: #ffc320 !important;
}

/* =================================
   10. EXAMPLE PROMPTS
================================= */

.examples button {
    background: var(--twin-surface) !important;
    color: #eeeeee !important;
    border: 1px solid var(--twin-border) !important;
    border-radius: 0 !important;
}

.examples button:hover {
    border-color: var(--twin-blue) !important;
    color: var(--twin-blue) !important;
}

/* =================================
   11. FOOTER
================================= */

footer {
    display: none !important;
}

/* =================================
   12. MOBILE
================================= */

@media (max-width: 640px) {
    .gradio-container {
        padding: 20px 12px !important;
    }

    h1 {
        font-size: 23px !important;
    }

    .chatbot {
        min-height: 70vh !important;
    }
}
"""


JS = """
() => {
  document.title = 'Digital Twin';

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  // Re-focus the message field whenever Gradio re-enables it
  // (i.e. after the assistant finishes responding).
  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""
