// Main visualization logic for MediMind

// Sample data - in a real app, this would come from an API
const sampleData = {
    labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
    adherenceRates: [85, 78, 92, 88],
    predictedRates: [82, 85, 87, 90]
};

// Initialize the dashboard
function initDashboard() {
    renderPredictionChart();
    renderStats();
}

// Render prediction chart
function renderPredictionChart() {
    const ctx = document.createElement('canvas');
    document.getElementById('prediction-chart').appendChild(ctx);
    
    // In a real app, you would use Chart.js or similar library
    console.log('Rendering prediction chart with data:', sampleData);
    
    // This is a placeholder - in a real app, you would use a charting library
    const chartInfo = document.createElement('div');
    chartInfo.innerHTML = `
        <p>Adherence tracking visualization will be displayed here.</p>
        <p>Sample data: ${sampleData.labels.join(', ')}</p>
        <p>Current adherence: ${sampleData.adherenceRates.join('%, ')}%</p>
        <p>Predicted: ${sampleData.predictedRates.join('%, ')}%</p>
    `;
    document.getElementById('prediction-chart').appendChild(chartInfo);
}

// Render statistics
function renderStats() {
    const stats = document.getElementById('stats');
    stats.innerHTML = `
        <div class="stat-item">
            <span class="stat-value">${Math.min(...sampleData.adherenceRates)}%</span>
            <span class="stat-label">Lowest Adherence</span>
        </div>
        <div class="stat-item">
            <span class="stat-value">${Math.max(...sampleData.adherenceRates)}%</span>
            <span class="stat-label">Highest Adherence</span>
        </div>
        <div class="stat-item">
            <span class="stat-value">${calculateAverage(sampleData.adherenceRates)}%</span>
            <span class="stat-label">Average Adherence</span>
        </div>
    `;
}

// Helper function to calculate average
function calculateAverage(arr) {
    return (arr.reduce((a, b) => a + b, 0) / arr.length).toFixed(1);
}

// Initialize the dashboard when the DOM is loaded
document.addEventListener('DOMContentLoaded', initDashboard);
