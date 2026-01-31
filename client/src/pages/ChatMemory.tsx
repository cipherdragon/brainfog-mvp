import { useState, useRef, useEffect } from "react";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { toast } from "sonner";
import { Loader2, Send, ArrowLeft, Brain, MessageCircle } from "lucide-react";
import { useLocation } from "wouter";

interface Message {
  id: string;
  type: "user" | "assistant";
  content: string;
  timestamp: Date;
  memories?: Array<{
    id: number;
    memory: string;
    similarity: number;
  }>;
}

/**
 * Chat Memory Page
 * Chat-like interface for querying memories with glassmorphic design
 */
export default function ChatMemory() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [query, setQuery] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [, setLocation] = useLocation();
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendQuery = async () => {
    if (!query.trim()) {
      toast.error("Please enter a question");
      return;
    }

    // Add user message
    const userMessage: Message = {
      id: Date.now().toString(),
      type: "user",
      content: query,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setQuery("");
    setIsLoading(true);

    try {
      const response = await fetch("https://8001-i1czg9te74neyspe1d2ak-8207a63b.us2.manus.computer/api/query", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ query: query.trim(), context: "" }),
      });

      if (!response.ok) {
        throw new Error("Failed to query memories");
      }

      const data = await response.json();

      // Add assistant message
      const assistantMessage: Message = {
        id: (Date.now() + 1).toString(),
        type: "assistant",
        content: data.response || "I couldn't find relevant memories for your query.",
        timestamp: new Date(),
        memories: data.relevant_memories || [],
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error) {
      console.error("Error querying memories:", error);
      toast.error("Failed to query memories. Please try again.");
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSendQuery();
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 relative overflow-hidden flex flex-col">
      {/* Animated background elements */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-0 left-1/4 w-96 h-96 bg-blue-500/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-0 right-1/4 w-96 h-96 bg-purple-500/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
      </div>

      <div className="relative z-10 flex flex-col h-full">
        {/* Header */}
        <div className="border-b border-white/10 backdrop-blur-md bg-white/5 sticky top-0">
          <div className="container mx-auto px-4 py-4 flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="p-2 rounded-lg bg-white/10 backdrop-blur-md border border-white/20">
                <MessageCircle className="w-6 h-6 text-purple-400" />
              </div>
              <h1 className="text-2xl font-bold text-white">Memory Chat</h1>
            </div>
            <Button
              variant="ghost"
              size="sm"
              onClick={() => setLocation("/")}
              className="text-foreground/70 hover:text-foreground"
            >
              <ArrowLeft className="w-4 h-4 mr-2" />
              Back
            </Button>
          </div>
        </div>

        {/* Messages container */}
        <div className="flex-1 overflow-y-auto container mx-auto px-4 py-8 max-w-2xl w-full">
          {messages.length === 0 ? (
            <div className="flex flex-col items-center justify-center h-full text-center">
              <div className="p-4 rounded-full bg-white/10 backdrop-blur-md border border-white/20 mb-4">
                <Brain className="w-12 h-12 text-blue-400" />
              </div>
              <h2 className="text-xl font-semibold text-foreground mb-2">
                Ask me anything about your memories
              </h2>
              <p className="text-foreground/60 max-w-sm">
                I'll search through your saved memories and provide relevant answers based on what you've stored.
              </p>
            </div>
          ) : (
            <div className="space-y-4">
              {messages.map((message) => (
                <div
                  key={message.id}
                  className={`flex ${
                    message.type === "user" ? "justify-end" : "justify-start"
                  }`}
                >
                  <div
                    className={`max-w-xs lg:max-w-md xl:max-w-lg px-4 py-3 rounded-xl ${
                      message.type === "user"
                        ? "bg-blue-600/80 text-white backdrop-blur-md border border-blue-500/50"
                        : "bg-white/10 text-foreground backdrop-blur-md border border-white/20"
                    }`}
                  >
                    <p className="text-sm">{message.content}</p>

                    {/* Show relevant memories */}
                    {message.memories && message.memories.length > 0 && (
                      <div className="mt-3 pt-3 border-t border-white/20 space-y-2">
                        <p className="text-xs font-semibold opacity-70">
                          Based on:
                        </p>
                        {message.memories.map((mem, idx) => (
                          <div
                            key={idx}
                            className="text-xs opacity-80 bg-white/5 p-2 rounded border border-white/10"
                          >
                            <div className="flex justify-between items-start gap-2">
                              <p className="line-clamp-2">{mem.memory}</p>
                              <span className="text-xs opacity-60 whitespace-nowrap">
                                {(mem.similarity * 100).toFixed(0)}%
                              </span>
                            </div>
                          </div>
                        ))}
                      </div>
                    )}

                    <p className="text-xs opacity-50 mt-2">
                      {message.timestamp.toLocaleTimeString([], {
                        hour: "2-digit",
                        minute: "2-digit",
                      })}
                    </p>
                  </div>
                </div>
              ))}
              {isLoading && (
                <div className="flex justify-start">
                  <div className="bg-white/10 text-foreground backdrop-blur-md border border-white/20 px-4 py-3 rounded-xl">
                    <div className="flex gap-2 items-center">
                      <Loader2 className="w-4 h-4 animate-spin" />
                      <span className="text-sm">Thinking...</span>
                    </div>
                  </div>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>
          )}
        </div>

        {/* Input area */}
        <div className="border-t border-white/10 backdrop-blur-md bg-white/5 sticky bottom-0">
          <div className="container mx-auto px-4 py-4 max-w-2xl w-full">
            <div className="flex gap-3">
              <Input
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="Ask about your memories..."
                disabled={isLoading}
                className="bg-white/10 border-white/20 text-foreground placeholder-foreground/50 backdrop-blur-md focus:ring-2 focus:ring-primary/50"
              />
              <Button
                onClick={handleSendQuery}
                disabled={isLoading || !query.trim()}
                size="icon"
                className="bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700"
              >
                {isLoading ? (
                  <Loader2 className="w-4 h-4 animate-spin" />
                ) : (
                  <Send className="w-4 h-4" />
                )}
              </Button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
