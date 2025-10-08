const { shell } = require('electron');
const path = require('path');

function openAnalyticsDashboard() {
  const filePath = path.join(__dirname, 'macro-analytics-dashboard.xlsx');
  shell.openPath(filePath).catch(err => console.error('Failed to open file:', err));
}

module.exports = { openAnalyticsDashboard };