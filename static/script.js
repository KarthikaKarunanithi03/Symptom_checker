document.addEventListener('DOMContentLoaded', () => {
    const analyzeBtn = document.getElementById('analyze-btn');
    const symptomsInput = document.getElementById('symptoms');
    const resultsSection = document.getElementById('results-section');
    const resultsContent = document.getElementById('results-content');
    const errorMsg = document.getElementById('error-msg');
    const loader = document.querySelector('.loader');
    const btnText = document.querySelector('.btn-text');

    analyzeBtn.addEventListener('click', async () => {
        const symptoms = symptomsInput.value.trim();

        if (!symptoms) {
            showError('Please describe your symptoms before analyzing.');
            return;
        }

        // Reset state
        hideError();
        resultsSection.classList.add('hidden');
        setLoading(true);

        try {
            const response = await fetch('/analyze', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ symptoms })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || 'Failed to analyze symptoms.');
            }

            displayResults(data.analysis);
        } catch (error) {
            showError(error.message);
        } finally {
            setLoading(false);
        }
    });

    function displayResults(data) {
        // Check if there's an error in the response
        if (data.error) {
            showError(data.error);
            return;
        }

        // Build HTML for structured results
        let html = '';

        // Risk Level Section
        if (data.risk_level) {
            const riskClass = data.risk_level.toLowerCase();
            html += `
                <div class="risk-section risk-${riskClass}">
                    <h3>Risk Level: ${data.risk_level}</h3>
                    <p>${data.risk_explanation || ''}</p>
                </div>
            `;
        }

        // Matched Diseases Section
        if (data.matched_diseases && data.matched_diseases.length > 0) {
            html += '<div class="diseases-section"><h3>Matched Diseases</h3>';

            data.matched_diseases.forEach((disease, index) => {
                html += `
                    <div class="disease-card">
                        <div class="disease-header">
                            <h4>${index + 1}. ${disease.disease_name}</h4>
                            <span class="specialist-badge">${disease.specialist || 'General Practitioner'}</span>
                        </div>
                        
                        <div class="disease-body">
                            <div class="symptoms-list">
                                <strong>Complete Symptom List:</strong>
                                <ul>
                                    ${disease.all_symptoms.map(symptom => `<li>${symptom}</li>`).join('')}
                                </ul>
                            </div>
                            
                            ${disease.urgency ? `
                                <div class="urgency-info">
                                    <strong>When to see doctor:</strong> ${disease.urgency}
                                </div>
                            ` : ''}
                        </div>
                    </div>
                `;
            });

            html += '</div>';
        }

        // General Recommendations
        if (data.general_recommendations) {
            html += `
                <div class="recommendations-section">
                    <h3>General Recommendations</h3>
                    <p>${data.general_recommendations}</p>
                </div>
            `;
        }

        resultsContent.innerHTML = html;
        resultsSection.classList.remove('hidden');

        // Scroll to results
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }

    function setLoading(isLoading) {
        analyzeBtn.disabled = isLoading;
        if (isLoading) {
            loader.classList.remove('hidden');
            btnText.classList.add('hidden');
        } else {
            loader.classList.add('hidden');
            btnText.classList.remove('hidden');
        }
    }

    function showError(message) {
        errorMsg.textContent = message;
        errorMsg.classList.remove('hidden');
    }

    function hideError() {
        errorMsg.classList.add('hidden');
    }
});
