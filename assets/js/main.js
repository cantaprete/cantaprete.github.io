document.addEventListener('DOMContentLoaded', () => {
    const domain = atob('amFjb3BvZG9uYXRpLml0')

    document.querySelectorAll('.email-link[data-string]').forEach(link => {
        const address = atob(link.dataset.string) + '@' + domain

        const subject = link.dataset.subject
        link.href = 'mailto:' + address + (subject ? '?subject=' + encodeURIComponent(subject) : '')
        link.textContent = address
        link.removeAttribute('data-string')
    })
})