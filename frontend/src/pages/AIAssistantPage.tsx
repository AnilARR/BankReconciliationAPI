
import { useEffect, useRef, useState, type FormEvent } from "react";
import { api } from "../api/endpoints";
import type { AIChatResponse } from "../api/types";

interface ChatMessage {
  role: "user" | "assistant";
  content: string;
  metadata?: AIChatResponse;
}

const SUGGESTED_PROMPTS = [
  "Explain the latest reconciliation run and its exceptions.",
  "How does transaction reconciliation work?",
  "Explain the ReconDesk banking application.",
];

export function AIAssistantPage() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [question, setQuestion] = useState("");
  const [conversationId, setConversationId] = useState<string | undefined>();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  function startNewChat() {
    setMessages([]);
    setConversationId(undefined);
    setQuestion("");
    setError("");
  }

  async function sendMessage(event?: FormEvent, prompt?: string) {
    event?.preventDefault();

    const text = (prompt ?? question).trim();
    if (!text || loading) return;

    setMessages((previous) => [
      ...previous,
      { role: "user", content: text },
    ]);
    setQuestion("");
    setError("");
    setLoading(true);

    try {
      const response = await api.aiChat({
        question: text,
        ...(conversationId ? { conversation_id: conversationId } : {}),
      });

      setConversationId(response.conversation_id);
      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: response.answer,
          metadata: response,
        },
      ]);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unable to contact the AI Assistant. Please try again.",
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="ai-page">
      <header className="page-header">
        <div>
          <h1>Banking Reconciliation Assistant</h1>
          <p>
            Ask questions about transactions, reconciliation runs and
            the ReconDesk application.
          </p>
        </div>
        <button
          type="button"
          className="btn btn-secondary"
          onClick={startNewChat}
        >
          + New chat
        </button>
      </header>

      <section className="card ai-chat-card">
        {messages.length === 0 ? (
          <div className="ai-welcome">
            <div className="ai-welcome-icon">✧</div>
            <h2>How can I help you today?</h2>
            <p>
              I'm your banking reconciliation assistant. Ask me a
              question to get started.
            </p>

            <div className="ai-suggestions">
              {SUGGESTED_PROMPTS.map((prompt) => (
                <button
                  type="button"
                  className="ai-suggestion"
                  key={prompt}
                  disabled={loading}
                  onClick={() => void sendMessage(undefined, prompt)}
                >
                  {prompt}
                  <span>→</span>
                </button>
              ))}
            </div>
          </div>
        ) : (
          <div className="ai-messages" aria-live="polite">
            {messages.map((message, index) => (
              <div
                className={`ai-message ai-message-${message.role}`}
                key={`${index}-${message.role}`}
              >
                <div className="ai-message-avatar">
                  {message.role === "user" ? "U" : "✧"}
                </div>

                <div className="ai-message-body">
                  <strong>
                    {message.role === "user" ? "You" : "AI Assistant"}
                  </strong>

                  <div className="ai-message-content">
                    {message.content}
                  </div>

                  {message.metadata && (
                    <div className="ai-message-meta">
                      <span className="badge">
                        {message.metadata.route}
                      </span>

                      {message.metadata.cached && (
                        <span className="badge">Cached response</span>
                      )}

                      {message.metadata.sources.length > 0 && (
                        <div className="ai-sources">
                          <strong>Sources</strong>
                          {message.metadata.sources.map((source, i) => (
                            <span key={`${source}-${i}`}>{source}</span>
                          ))}
                        </div>
                      )}
                    </div>
                  )}
                </div>
              </div>
            ))}

            {loading && (
              <div className="ai-typing">
                <span className="spinner" />
                AI Assistant is thinking...
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>
        )}

        {error && <div className="alert alert-error">{error}</div>}

        <form
          className="ai-composer"
          onSubmit={(event) => void sendMessage(event)}
        >
          <textarea
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            placeholder="Ask about transactions, reconciliation or banking..."
            rows={2}
            maxLength={2000}
            disabled={loading}
            aria-label="Your question"
            onKeyDown={(event) => {
              if (event.key === "Enter" && !event.shiftKey) {
                event.preventDefault();
                void sendMessage();
              }
            }}
          />

          <div className="ai-composer-footer">
            <span>Shift + Enter for a new line</span>
            <button
              type="submit"
              className="btn btn-primary"
              disabled={loading || !question.trim()}
            >
              {loading ? "Sending..." : "Send ↑"}
            </button>
          </div>
        </form>
      </section>
    </div>
  );
}
