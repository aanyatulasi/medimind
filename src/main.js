// Fetch and display adherence data from logs.csv
fetch("src/data/logs.csv")
    .then(response => response.text())
    .then(data => {
        const lines = data.trim().split("\n").slice(1);
        const adherence = lines.map(line => line.split(",")[4]);
        const rate = (adherence.filter(x => x === "1").length / adherence.length * 100).toFixed(1);
        
        // Display adherence rate
        document.getElementById("prediction").innerHTML = 
            `<h2>Current Adherence Rate: ${rate}%</h2>`;
        
        // Add some sample chart data (in a real app, this would be dynamic)
        const chartData = {
            labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
            adherence: Array(7).fill(0).map(() => Math.floor(Math.random() * 30) + 70)
        };
        
        // Simple chart rendering (in a real app, use a proper charting library)
        const chartElement = document.getElementById('chart');
        chartElement.innerHTML = `
            <div style="width: 100%; height: 300px; padding: 1rem;">
                <h3>Weekly Adherence Trend</h3>
                <div style="display: flex; height: 200px; align-items: flex-end; justify-content: space-around; margin-top: 2rem;">
                    ${chartData.labels.map((day, i) => `
                        <div style="display: flex; flex-direction: column; align-items: center; width: 10%;">
                            <div style="width: 30px; height: ${chartData.adherence[i]}%; background: #2d7a7b; margin: 0 5px; position: relative;">
                                <span style="position: absolute; top: -25px; left: 50%; transform: translateX(-50%); font-size: 12px;">${chartData.adherence[i]}%</span>
                            </div>
                            <span style="margin-top: 10px; font-size: 14px;">${day}</span>
                        </div>
                    `).join('')}
                </div>
            </div>
        `;
        
        // Get AI coach feedback
        getAICoachFeedback();
    })
    .catch(error => {
        console.error("Error loading adherence data:", error);
        document.getElementById("prediction").innerHTML = 
            `<p style="color: #dc3545;">Error loading adherence data. Please try again later.</p>`;
    });

// Get AI coach feedback
async function getAICoachFeedback() {
    try {
        // In a real app, this would call your Python backend
        // For now, we'll use a simple mock response
        const days = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
        const moods = ['stressed', 'tired', 'neutral', 'happy', 'energized'];
        
        const today = new Date().getDay(); // 0 (Sun) to 6 (Sat)
        const randomMood = moods[Math.floor(Math.random() * moods.length)];
        const randomEnergy = Math.floor(Math.random() * 10) + 1;
        
        // In a real app, you would make an API call to your Python backend here
        // const response = await fetch('/api/coach-feedback', {
        //     method: 'POST',
        //     headers: { 'Content-Type': 'application/json' },
        //     body: JSON.stringify({ day: today, mood: randomMood, energy: randomEnergy })
        // });
        // const data = await response.json();
        
        // For demo purposes, we'll use a mock response
        const mockResponses = [
            "⚠️ High chance of skipping. Try setting an alarm 10 mins early!",
            "🕐 Slight risk — stay consistent, small steps build health.",
            "✅ Excellent routine! Keep building that streak!"
        ];
        const randomResponse = mockResponses[Math.floor(Math.random() * mockResponses.length)];
        
        // Display the coach's message with animation
        const coachMessage = document.getElementById('coach-message');
        coachMessage.textContent = randomResponse;
        coachMessage.classList.add('fade-in');
        
        // Add a tip based on the time of day
        const hour = new Date().getHours();
        let tip = "";
        
        if (hour < 12) {
            tip = "💡 Morning tip: Take your medication with breakfast to build a consistent routine.";
        } else if (hour < 18) {
            tip = "💡 Afternoon tip: Set a reminder for your next dose to stay on track.";
        } else {
            tip = "💡 Evening tip: Prepare tomorrow's medication in advance to avoid missing a dose.";
        }
        
        // Add the tip after a short delay
        setTimeout(() => {
            const tipElement = document.createElement('div');
            tipElement.style.marginTop = '1rem';
            tipElement.style.paddingTop = '1rem';
            tipElement.style.borderTop = '1px dashed #ddd';
            tipElement.textContent = tip;
            tipElement.classList.add('fade-in');
            coachMessage.appendChild(tipElement);
        }, 1000);
        
    } catch (error) {
        console.error("Error getting AI coach feedback:", error);
        document.getElementById('coach-message').textContent = 
            "Unable to load coach's advice at the moment. Please check back later.";
    }
}

// Refresh data every 5 minutes (300000 ms)
setInterval(() => {
    location.reload();
}, 300000);
