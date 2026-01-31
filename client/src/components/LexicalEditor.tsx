import { useCallback, useState } from "react";
import { Textarea } from "@/components/ui/textarea";

interface LexicalEditorProps {
  onTextChange: (text: string) => void;
  placeholder?: string;
  initialValue?: string;
}

/**
 * Memory text editor with glassmorphic design
 * Uses Textarea component for memory input
 */
export default function LexicalEditor({
  onTextChange,
  placeholder = "Write your memory here...",
  initialValue = "",
}: LexicalEditorProps) {
  const [value, setValue] = useState(initialValue);

  const handleChange = useCallback(
    (e: React.ChangeEvent<HTMLTextAreaElement>) => {
      const text = e.target.value;
      setValue(text);
      onTextChange(text);
    },
    [onTextChange]
  );

  return (
    <div className="relative w-full">
      <Textarea
        value={value}
        onChange={handleChange}
        placeholder={placeholder}
        className="min-h-[200px] w-full resize-none rounded-xl bg-white/10 px-4 py-3 text-foreground placeholder-foreground/50 backdrop-blur-md border border-white/20 transition-all duration-200 focus:outline-none focus:ring-2 focus:ring-primary/50 focus:border-white/40"
      />
    </div>
  );
}
