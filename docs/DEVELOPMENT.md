# Development Guide

## Code Style

- Use ES6+ JavaScript features
- Follow Airbnb JavaScript Style Guide where applicable
- Write meaningful commit messages
- Add comments for complex logic

## Working with LLMs

### Prompt Engineering Guidelines

1. **Be explicit and specific**: The LLM responds better to clear instructions
2. **Set persona**: Establish the LLM's role (e.g., "You are a neutral mediator")
3. **Provide context**: Give the LLM enough background about the conversation
4. **Test iteratively**: Try prompts and refine based on outputs

### Example Prompt Structure

```javascript
const prompt = `
You are a neutral, empathetic dialogue mediator helping people with different viewpoints understand each other.

Your role is to:
1. Listen carefully to each person's perspective
2. Identify underlying values and concerns
3. Find areas of common ground
4. Ask thoughtful, open-ended questions
5. Maintain a respectful, non-judgmental tone

Previous conversation:
${conversationHistory}

User says: "${userMessage}"

Provide:
1. A reflective summary showing understanding of their viewpoint
2. One or two clarifying questions to deepen understanding
3. (Optional) A gentle challenge if you notice harmful assumptions
`;
```

## Adding New Features

1. Create a feature branch: `git checkout -b feature/your-feature-name`
2. Implement the feature
3. Write tests (when applicable)
4. Update documentation
5. Submit a pull request with a clear description

## Testing

Run all tests:
```bash
npm test
```

Run specific test file:
```bash
npm test path/to/test.spec.js
```

## API Integration

When adding new LLM provider integrations:

1. Create a service in `backend/src/services/`
2. Implement a consistent interface:
   - `generateResponse(prompt, options)`
   - `streamResponse(prompt, options)` (if streaming is needed)
3. Add configuration options to `.env.example`
4. Write unit tests

## Frontend Development

### Component Structure

```
components/
├── Common/
│   ├── Button.jsx
│   ├── Input.jsx
│   └── Modal.jsx
├── Dialogue/
│   ├── ChatInterface.jsx
│   ├── MessageBubble.jsx
│   └── SuggestionCard.jsx
└── Perspective/
    ├── PerspectiveCard.jsx
    └── TopicExplorer.jsx
```

### State Management

For now, use React's built-in hooks (`useState`, `useEffect`, `useContext`). If the app grows complex, consider Redux or Zustand.

### Styling

- Use CSS modules for component-specific styles
- Keep global styles in `frontend/src/styles/index.css`
- Follow the existing design system in `frontend/src/styles/App.css`

## Safety and Moderation

When implementing dialogue features:

1. **Always validate input**: Check for harmful content before sending to LLM
2. **Rate limiting**: Prevent abuse by limiting API calls per user
3. **Content filtering**: Use LLM provider's moderation features where available
4. **Human review**: For sensitive topics, consider adding a review queue

## Performance Considerations

- **Caching**: Cache LLM responses where appropriate
- **Debouncing**: Debounce user input to reduce API calls
- **Streaming**: Use streaming responses for better UX when possible
- **Pagination**: For lists of perspectives or topics, implement pagination

## Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

### Pull Request Checklist

- [ ] Tests pass locally
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] Commit messages follow conventional commits
- [ ] No console errors in browser or terminal
