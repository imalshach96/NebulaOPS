import { ChatMessage, ChatResponse } from '../types/chat';

const API_URL = 'http://localhost:8000'; // Configure based on environment

export class AgentChatAPI {
  static async sendMessage(message: string, userId: string): Promise<ChatResponse> {
    try {
      const response = await fetch(`${API_URL}/chat/message`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message,
          user_id: userId,
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      return data;
    } catch (error) {
      console.error('Error sending message:', error);
      throw error;
    }
  }
}