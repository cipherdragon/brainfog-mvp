import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { toast } from "sonner";
import LexicalEditor from "@/components/LexicalEditor";
import { Loader2, ArrowLeft, Brain } from "lucide-react";
import { useLocation } from "wouter";

/**
 * Add Memory Page
 * Glassmorphic design with Lexical editor for creating new memories
 */
export default function AddMemory() {
  const [memory, setMemory] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [, setLocation] = useLocation();

  const handleAddMemory = async () => {
    if (!memory.trim()) {
      toast.error("Please write a memory before saving");
      return;
    }

    setIsLoading(true);
    try {
      const response = await fetch("https://8001-i1czg9te74neyspe1d2ak-8207a63b.us2.manus.computer/api/memory", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ memory: memory.trim() }),
      });

      if (!response.ok) {
        throw new Error("Failed to save memory");
      }

      const data = await response.json();
      toast.success("Memory saved successfully!");
      setMemory("");
      
      // Redirect to dashboard after a short delay
      setTimeout(() => {
        setLocation("/");
      }, 1000);
    } catch (error) {
      console.error("Error saving memory:", error);
      toast.error("Failed to save memory. Please try again.");
    } finally {
      setIsLoading(false);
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
        <div className="flex items-center justify-between mb-8">
          <div className="flex items-center gap-3">
            <div className="p-2 rounded-lg bg-white/10 backdrop-blur-md border border-white/20">
              <Brain className="w-6 h-6 text-blue-400" />
            </div>
            <h1 className="text-3xl font-bold text-white">Add Memory</h1>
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

        {/* Main card with glassmorphic effect */}
        <Card className="max-w-2xl mx-auto bg-white/10 backdrop-blur-xl border border-white/20 shadow-2xl">
          <div className="p-8">
            <div className="mb-6">
              <label className="block text-sm font-semibold text-foreground mb-3">
                What do you want to remember?
              </label>
              <p className="text-sm text-foreground/60 mb-4">
                Write anything you'd like to save. The system will automatically extract keywords and tags.
              </p>
            </div>

            {/* Lexical Editor */}
            <div className="mb-6">
              <LexicalEditor
                onTextChange={setMemory}
                placeholder="I met Sarah at the conference... She is a software engineer from Google..."
                initialValue={memory}
              />
            </div>

            {/* Character count */}
            <div className="flex items-center justify-between mb-6">
              <span className="text-xs text-foreground/50">
                {memory.length} characters
              </span>
              <span className="text-xs text-foreground/50">
                {memory.split(/\s+/).filter(Boolean).length} words
              </span>
            </div>

            {/* Action buttons */}
            <div className="flex gap-3">
              <Button
                variant="outline"
                onClick={() => {
                  setMemory("");
                  setLocation("/");
                }}
                className="flex-1"
              >
                Cancel
              </Button>
              <Button
                onClick={handleAddMemory}
                disabled={isLoading || !memory.trim()}
                className="flex-1 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700"
              >
                {isLoading ? (
                  <>
                    <Loader2 className="w-4 h-4 mr-2 animate-spin" />
                    Saving...
                  </>
                ) : (
                  "Save Memory"
                )}
              </Button>
            </div>

            {/* Info text */}
            <div className="mt-6 p-4 rounded-lg bg-blue-500/10 border border-blue-500/20">
              <p className="text-xs text-blue-300">
                💡 <span className="font-semibold">Tip:</span> Be specific and detailed in your memories. The more context you provide, the better the system can help you recall information later.
              </p>
            </div>
          </div>
        </Card>
      </div>
    </div>
  );
}
