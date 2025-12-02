import { useState, useEffect } from 'react';
import { MessageCircle, Send } from 'lucide-react';
import { getUserMessages } from '../services/api';

export default function Messages({ currentUser }) {
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedConversation, setSelectedConversation] = useState(null);

  useEffect(() => {
    if (currentUser) {
      loadMessages();
    }
  }, [currentUser]);

  const loadMessages = async () => {
    try {
      setLoading(true);
      const response = await getUserMessages(currentUser.user_id);
      setMessages(response.data);
    } catch (error) {
      console.error('Error loading messages:', error);
    } finally {
      setLoading(false);
    }
  };

  // Group messages by conversation (sender/receiver pair)
  const groupedMessages = messages.reduce((acc, msg) => {
    const otherUserId = msg.sender_id === currentUser.user_id ? msg.receiver_id : msg.sender_id;
    const otherUserName = msg.sender_id === currentUser.user_id ? msg.receiver_name : msg.sender_name;
    
    if (!acc[otherUserId]) {
      acc[otherUserId] = {
        userId: otherUserId,
        userName: otherUserName,
        messages: [],
      };
    }
    acc[otherUserId].messages.push(msg);
    return acc;
  }, {});

  const conversations = Object.values(groupedMessages);

  if (!currentUser) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="text-center py-12">
          <p className="text-gray-600">Please login to view your messages</p>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <h1 className="text-3xl font-bold mb-6 flex items-center space-x-2">
        <MessageCircle className="h-8 w-8 text-primary-600" />
        <span>Messages</span>
      </h1>

      {loading ? (
        <div className="text-center py-12">
          <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
        </div>
      ) : conversations.length === 0 ? (
        <div className="text-center py-12 card">
          <MessageCircle className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <p className="text-gray-600 text-lg">No messages yet</p>
          <p className="text-gray-500 mt-2">
            Start a conversation by contacting sellers on item pages
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Conversations List */}
          <div className="lg:col-span-1 card">
            <h2 className="font-semibold text-lg mb-4">Conversations</h2>
            <div className="space-y-2">
              {conversations.map((conv) => (
                <button
                  key={conv.userId}
                  onClick={() => setSelectedConversation(conv)}
                  className={`w-full text-left p-3 rounded-lg transition ${
                    selectedConversation?.userId === conv.userId
                      ? 'bg-primary-100 border-primary-500'
                      : 'hover:bg-gray-100 border-transparent'
                  } border-2`}
                >
                  <div className="flex items-center space-x-3">
                    <div className="w-10 h-10 bg-primary-100 rounded-full flex items-center justify-center">
                      <span className="text-primary-600 font-semibold">
                        {conv.userName?.[0]?.toUpperCase()}
                      </span>
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="font-medium truncate">{conv.userName}</p>
                      <p className="text-sm text-gray-600 truncate">
                        {conv.messages[conv.messages.length - 1].message_text}
                      </p>
                    </div>
                    {conv.messages.some(m => !m.is_read && m.receiver_id === currentUser.user_id) && (
                      <div className="w-2 h-2 bg-primary-600 rounded-full"></div>
                    )}
                  </div>
                </button>
              ))}
            </div>
          </div>

          {/* Message Thread */}
          <div className="lg:col-span-2 card">
            {selectedConversation ? (
              <>
                <div className="border-b pb-4 mb-4">
                  <div className="flex items-center space-x-3">
                    <div className="w-10 h-10 bg-primary-100 rounded-full flex items-center justify-center">
                      <span className="text-primary-600 font-semibold text-lg">
                        {selectedConversation.userName?.[0]?.toUpperCase()}
                      </span>
                    </div>
                    <div>
                      <p className="font-semibold">{selectedConversation.userName}</p>
                      <p className="text-sm text-gray-600">
                        {selectedConversation.messages.length} message
                        {selectedConversation.messages.length !== 1 ? 's' : ''}
                      </p>
                    </div>
                  </div>
                </div>

                <div className="space-y-4 max-h-96 overflow-y-auto mb-4">
                  {selectedConversation.messages.map((msg) => {
                    const isMe = msg.sender_id === currentUser.user_id;
                    return (
                      <div
                        key={msg.message_id}
                        className={`flex ${isMe ? 'justify-end' : 'justify-start'}`}
                      >
                        <div
                          className={`max-w-xs lg:max-w-md px-4 py-2 rounded-lg ${
                            isMe
                              ? 'bg-primary-600 text-white'
                              : 'bg-gray-100 text-gray-900'
                          }`}
                        >
                          <p className="text-sm">{msg.message_text}</p>
                          <p
                            className={`text-xs mt-1 ${
                              isMe ? 'text-primary-100' : 'text-gray-500'
                            }`}
                          >
                            {new Date(msg.sent_time).toLocaleString()}
                          </p>
                          {msg.listing_title && (
                            <p className={`text-xs mt-1 ${isMe ? 'text-primary-100' : 'text-gray-500'}`}>
                              Re: {msg.listing_title}
                            </p>
                          )}
                        </div>
                      </div>
                    );
                  })}
                </div>

                <div className="flex items-center space-x-2 pt-4 border-t">
                  <input
                    type="text"
                    placeholder="Type a message..."
                    className="input"
                    disabled
                  />
                  <button className="btn btn-primary" disabled>
                    <Send className="h-5 w-5" />
                  </button>
                </div>
                <p className="text-xs text-gray-500 mt-2 text-center">
                  Reply functionality coming soon - use product detail pages to send messages
                </p>
              </>
            ) : (
              <div className="text-center py-12 text-gray-500">
                Select a conversation to view messages
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

