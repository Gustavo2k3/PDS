const express = require('express');
const router = express.Router();
const studyController = require('../controllers/studyController');
const authMiddleware = require('../middleware/authMiddleware');

router.use(authMiddleware);

// Sessões
router.get('/sessions', studyController.getSessions);
router.post('/sessions', studyController.logSession);

// Metas
router.get('/goals', studyController.getGoal);
router.post('/goals', studyController.setGoal);

// Revisões
router.get('/revisions', studyController.getRevisions);
router.patch('/revisions/:id/complete', studyController.completeRevision);

// Dashboard
router.get('/dashboard', studyController.getDashboardStats);

module.exports = router;
