export interface ChatMessage {
  text: string;
  sender: 'user' | 'ai';
  timestamp: Date;
  recommendations?: string[];
}

export interface ChatResponse {
  message: string;
  recommendations: string[];
  metadata: {
    agents: Array<{
      task_type: string;
      result_summary: any;
    }>;
  };
}

export interface ChatState {
  messages: ChatMessage[];
  loading: boolean;
  error: string | null;
}