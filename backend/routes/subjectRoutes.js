const express = require('express');
const router = express.Router();
const subjectController = require('../controllers/subjectController');

router.get('/', subjectController.getSubjects);
router.post('/', subjectController.createSubject);
app.delete("/subjects/:id", subjectController.deleteSubject);

module.exports = router;


