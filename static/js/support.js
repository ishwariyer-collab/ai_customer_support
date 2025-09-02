// AI Support System JavaScript

class AISupport {
    constructor() {
        this.setupEventListeners();
    }

    setupEventListeners() {
        // AI Response Generation
        const generateBtn = document.getElementById('generateAiBtn');
        if (generateBtn) {
            generateBtn.addEventListener('click', this.handleAIGeneration.bind(this));
        }

        // Response form handling
        const messageField = document.getElementById('id_message');
        if (messageField) {
            messageField.addEventListener('input', this.handleMessageInput.bind(this));
        }

        // Initialize tooltips
        this.initTooltips();
    }

    async handleAIGeneration(event) {
        const btn = event.target;
        const ticketId = btn.dataset.ticketId;
        const messageField = document.getElementById('id_message');
        const isAiGeneratedField = document.getElementById('isAiGenerated');
        
        if (!ticketId || !messageField) return;

        const originalText = btn.innerHTML;
        btn.disabled = true;
        btn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Generating...';

        try {
            const response = await fetch(`/support/tickets/${ticketId}/ai-response/`, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': this.getCSRFToken(),
                    'Content-Type': 'application/json',
                }
            });

            const data = await response.json();
            
            if (data.success) {
                messageField.value = data.response;
                if (isAiGeneratedField) {
                    isAiGeneratedField.value = 'true';
                }
                btn.classList.remove('btn-info');
                btn.classList.add('btn-success');
                btn.innerHTML = '<i class="fas fa-check me-2"></i>AI Response Generated';
            } else {
                throw new Error(data.error || 'Failed to generate AI response');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showAlert('Error generating AI response: ' + error.message, 'danger');
            btn.innerHTML = originalText;
        } finally {
            btn.disabled = false;
        }
    }

    handleMessageInput(event) {
        const generateBtn = document.getElementById('generateAiBtn');
        const isAiGeneratedField = document.getElementById('isAiGenerated');
        
        if (generateBtn && generateBtn.classList.contains('btn-success')) {
            generateBtn.innerHTML = '<i class="fas fa-robot me-2"></i>Generate AI Response';
            generateBtn.classList.remove('btn-success');
            generateBtn.classList.add('btn-info');
            if (isAiGeneratedField) {
                isAiGeneratedField.value = 'false';
            }
        }
    }

    initTooltips() {
        const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }

    getCSRFToken() {
        const csrfInput = document.querySelector('[name=csrfmiddlewaretoken]');
        return csrfInput ? csrfInput.value : '';
    }

    showAlert(message, type = 'info') {
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
        alertDiv.role = 'alert';
        alertDiv.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        `;

        const mainContent = document.querySelector('main');
        if (mainContent) {
            mainContent.insertBefore(alertDiv, mainContent.firstChild);
        }
    }
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new AISupport();
});
