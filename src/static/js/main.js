document.addEventListener('DOMContentLoaded', () => {
    const toggleOptionsBtn = document.getElementById('toggle-options');
    const advancedOptions = document.getElementById('advanced-options');
    const shortenForm = document.getElementById('shorten-form');
    const resultContainer = document.getElementById('result-container');
    const resultLink = document.getElementById('result-link');
    const statsLink = document.getElementById('stats-link');
    const copyBtn = document.getElementById('copy-btn');
    const closeResultBtn = document.getElementById('close-result');

    // Toggle advanced options
    toggleOptionsBtn.addEventListener('click', () => {
        advancedOptions.classList.toggle('show');
        toggleOptionsBtn.classList.toggle('active');
    });

    // Handle form submission
    shortenForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const originalUrl = document.getElementById('original-url').value;
        const customAlias = document.getElementById('custom-alias').value;
        const expirationDate = document.getElementById('expiration-date').value;
        const submitBtn = document.getElementById('shorten-btn');

        // Loading state
        const originalBtnText = submitBtn.innerHTML;
        submitBtn.innerHTML = '<i data-lucide="loader-2" class="spin"></i><span>Shortening...</span>';
        submitBtn.disabled = true;
        lucide.createIcons();

        // Build payload
        const payload = {
            original_url: originalUrl,
        };
        
        if (customAlias) payload.custom_alias = customAlias;
        if (expirationDate) payload.expires_at = new Date(expirationDate).toISOString();

        try {
            const response = await fetch('/api/v1/shorten', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(payload),
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || 'Something went wrong');
            }

            // Success
            const baseUrl = window.location.origin;
            const shortUrl = `${baseUrl}/${data.short_id}`;
            const statsUrl = `${baseUrl}/stats/${data.short_id}`;

            resultLink.href = shortUrl;
            resultLink.textContent = shortUrl;
            
            statsLink.href = statsUrl;
            statsLink.textContent = statsUrl;

            resultContainer.classList.remove('hidden');
            
            // Scroll to result slightly smoothly
            resultContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
            
            showToast('URL successfully shortened!', 'success');
            shortenForm.reset();
            
            // Hide advanced options if open
            if(advancedOptions.classList.contains('show')){
                advancedOptions.classList.remove('show');
                toggleOptionsBtn.classList.remove('active');
            }

        } catch (error) {
            showToast(error.message, 'error');
        } finally {
            // Restore button state
            submitBtn.innerHTML = originalBtnText;
            submitBtn.disabled = false;
            lucide.createIcons();
        }
    });

    // Copy to clipboard
    copyBtn.addEventListener('click', () => {
        const urlToCopy = resultLink.textContent;
        navigator.clipboard.writeText(urlToCopy).then(() => {
            const icon = copyBtn.querySelector('i');
            const span = copyBtn.querySelector('span');
            
            // Visual feedback
            icon.setAttribute('data-lucide', 'check');
            span.textContent = 'Copied!';
            lucide.createIcons();
            
            setTimeout(() => {
                icon.setAttribute('data-lucide', 'copy');
                span.textContent = 'Copy';
                lucide.createIcons();
            }, 2000);
            
            showToast('Copied to clipboard!', 'success');
        }).catch(() => {
            showToast('Failed to copy', 'error');
        });
    });

    // Close result
    closeResultBtn.addEventListener('click', () => {
        resultContainer.classList.add('hidden');
    });

    // Toast notification system
    function showToast(message, type = 'success') {
        // Remove existing toast if any
        const existingToast = document.querySelector('.toast');
        if (existingToast) {
            existingToast.remove();
        }

        const toast = document.createElement('div');
        toast.className = `toast toast-${type}`;
        
        const icon = type === 'success' ? 'check-circle' : 'alert-circle';
        
        toast.innerHTML = `
            <i data-lucide="${icon}"></i>
            <span>${message}</span>
        `;
        
        document.body.appendChild(toast);
        lucide.createIcons();
        
        // Show animation
        setTimeout(() => toast.classList.add('show'), 10);
        
        // Hide and remove after 3s
        setTimeout(() => {
            toast.classList.remove('show');
            setTimeout(() => toast.remove(), 300);
        }, 3000);
    }
    
    // Add CSS for spinner
    const style = document.createElement('style');
    style.innerHTML = `
        .spin { animation: spin 1s linear infinite; }
        @keyframes spin { 100% { transform: rotate(360deg); } }
    `;
    document.head.appendChild(style);
});
