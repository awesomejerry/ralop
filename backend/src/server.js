const express = require('express');
const cors = require('cors');
require('dotenv').config();

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());

// Routes
app.get('/health', (req, res) => {
  res.json({ status: 'healthy', message: 'Ralop server is running' });
});

// Import routes (to be implemented)
// const dialogueRoutes = require('./routes/dialogue');
// const perspectiveRoutes = require('./routes/perspective');

// app.use('/api/dialogue', dialogueRoutes);
// app.use('/api/perspective', perspectiveRoutes);

// Error handling
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ error: 'Something went wrong!' });
});

app.listen(PORT, () => {
  console.log(`Ralop server running on port ${PORT}`);
});
