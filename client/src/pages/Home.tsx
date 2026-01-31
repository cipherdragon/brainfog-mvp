import { useState, useEffect } from "react";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Link } from "wouter";
import { Loader2, Plus, MessageCircle, Brain, Tag, Trash2 } from "lucide-react";
import { toast } from "sonner";

interface Memory {
  id: number;
  memory: string;
  timestamp: string;
  keywords: Array<{ id: number; word: string }>;
  nametags: Array<{ id: number; word: string }>;
}

/**
 * Dashboard Home Page
 * Shows list of memories with glassmorphic design
 */
export default function Home() {
  const [memories, setMemories] = useState<Memory[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    fetchMemories();
  }, []);

  const fetchMemories = async () => {
    try {
      const response = await fetch("https://8001-i1czg9te74neyspe1d2ak-8207a63b.us2.manus.computer/api/memory");
      if (!response.ok) {
        throw new Error("Failed to fetch memories");
      }
      const data = await response.json();
      setMemories(data || []);
    } catch (error) {
      console.error("Error fetching memories:", error);
      toast.error("Failed to load memories");
    } finally {
      setIsLoading(false);
    }
  };

  const handleDeleteMemory = async (id: number) => {
    if (!confirm("Are you sure you want to delete this memory?")) {
      return;
    }

    try {
      const response = await fetch(`https://8001-i1czg9te74neyspe1d2ak-8207a63b.us2.manus.computer/api/memory/${id}`, {
        method: "DELETE",
      });

      if (!response.ok) {
        throw new Error("Failed to delete memory");
      }

      setMemories((prev) => prev.filter((m) => m.id !== id));
      toast.success("Memory deleted successfully");
    } catch (error) {
      console.error("Error deleting memory:", error);
      toast.error("Failed to delete memory");
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 relative overflow-hidden">
      {/* Animated background elements */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-0 left-1/4 w-96 h-96 bg-blue-500/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-0 right-1/4 w-96 h-96 bg-purple-500/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
      </div>

      <div className="relative z-10 container mx-auto px-4 py-8">
        {/* Header */}
        <div className="mb-12">
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center gap-3">
              <div className="p-3 rounded-lg bg-white/10 backdrop-blur-md border border-white/20">
                <Brain className="w-8 h-8 text-blue-400" />
              </div>
              <div>
                <h1 className="text-4xl font-bold text-white">BrainFog</h1>
                <p className="text-foreground/60 text-sm">Your AI-powered memory assistant</p>
              </div>
            </div>
            <div className="flex gap-3">
              <Link href="/chat">
                <Button className="bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700">
                  <MessageCircle className="w-4 h-4 mr-2" />
                  Chat
                </Button>
              </Link>
              <Link href="/add-memory">
                <Button className="bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-700 hover:to-cyan-700">
                  <Plus className="w-4 h-4 mr-2" />
                  Add Memory
                </Button>
              </Link>
            </div>
          </div>
        </div>

        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
          <Card className="bg-white/10 backdrop-blur-xl border border-white/20 p-6">
            <div className="text-3xl font-bold text-blue-400">{memories.length}</div>
            <p className="text-foreground/60 text-sm mt-1">Total Memories</p>
          </Card>
          <Card className="bg-white/10 backdrop-blur-xl border border-white/20 p-6">
            <div className="text-3xl font-bold text-purple-400">
              {memories.reduce((sum, m) => sum + m.keywords.length, 0)}
            </div>
            <p className="text-foreground/60 text-sm mt-1">Keywords Extracted</p>
          </Card>
          <Card className="bg-white/10 backdrop-blur-xl border border-white/20 p-6">
            <div className="text-3xl font-bold text-pink-400">
              {memories.reduce((sum, m) => sum + m.nametags.length, 0)}
            </div>
            <p className="text-foreground/60 text-sm mt-1">Nametags Found</p>
          </Card>
        </div>

        {/* Memories list */}
        <div>
          <h2 className="text-2xl font-bold text-white mb-6">Your Memories</h2>

          {isLoading ? (
            <div className="flex items-center justify-center py-12">
              <Loader2 className="w-8 h-8 animate-spin text-blue-400" />
            </div>
          ) : memories.length === 0 ? (
            <Card className="bg-white/10 backdrop-blur-xl border border-white/20 p-12 text-center">
              <div className="p-4 rounded-full bg-white/10 border border-white/20 w-16 h-16 flex items-center justify-center mx-auto mb-4">
                <Brain className="w-8 h-8 text-foreground/40" />
              </div>
              <h3 className="text-lg font-semibold text-foreground mb-2">
                No memories yet
              </h3>
              <p className="text-foreground/60 mb-6">
                Start by adding your first memory. The system will automatically extract keywords and tags.
              </p>
              <Link href="/add-memory">
                <Button className="bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-700 hover:to-cyan-700">
                  <Plus className="w-4 h-4 mr-2" />
                  Add Your First Memory
                </Button>
              </Link>
            </Card>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {memories.map((memory) => (
                <Card
                  key={memory.id}
                  className="bg-white/10 backdrop-blur-xl border border-white/20 p-6 hover:bg-white/15 transition-all duration-200 group"
                >
                  {/* Memory text */}
                  <p className="text-foreground line-clamp-3 mb-4 text-sm leading-relaxed">
                    {memory.memory}
                  </p>

                  {/* Keywords */}
                  {memory.keywords.length > 0 && (
                    <div className="mb-4">
                      <div className="flex items-center gap-2 mb-2">
                        <Tag className="w-4 h-4 text-blue-400" />
                        <span className="text-xs font-semibold text-foreground/70">
                          Keywords
                        </span>
                      </div>
                      <div className="flex flex-wrap gap-2">
                        {memory.keywords.slice(0, 3).map((kw) => (
                          <span
                            key={kw.id}
                            className="px-2 py-1 rounded-full bg-blue-500/20 border border-blue-500/50 text-xs text-blue-300"
                          >
                            {kw.word}
                          </span>
                        ))}
                        {memory.keywords.length > 3 && (
                          <span className="px-2 py-1 text-xs text-foreground/50">
                            +{memory.keywords.length - 3} more
                          </span>
                        )}
                      </div>
                    </div>
                  )}

                  {/* Nametags */}
                  {memory.nametags.length > 0 && (
                    <div className="mb-4">
                      <div className="flex items-center gap-2 mb-2">
                        <Brain className="w-4 h-4 text-purple-400" />
                        <span className="text-xs font-semibold text-foreground/70">
                          Entities
                        </span>
                      </div>
                      <div className="flex flex-wrap gap-2">
                        {memory.nametags.slice(0, 3).map((nt) => (
                          <span
                            key={nt.id}
                            className="px-2 py-1 rounded-full bg-purple-500/20 border border-purple-500/50 text-xs text-purple-300"
                          >
                            {nt.word}
                          </span>
                        ))}
                        {memory.nametags.length > 3 && (
                          <span className="px-2 py-1 text-xs text-foreground/50">
                            +{memory.nametags.length - 3} more
                          </span>
                        )}
                      </div>
                    </div>
                  )}

                  {/* Timestamp and delete button */}
                  <div className="flex items-center justify-between pt-4 border-t border-white/10">
                    <span className="text-xs text-foreground/50">
                      {new Date(memory.timestamp).toLocaleDateString()}
                    </span>
                    <Button
                      variant="ghost"
                      size="sm"
                      onClick={() => handleDeleteMemory(memory.id)}
                      className="text-foreground/50 hover:text-red-400 opacity-0 group-hover:opacity-100 transition-opacity"
                    >
                      <Trash2 className="w-4 h-4" />
                    </Button>
                  </div>
                </Card>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
