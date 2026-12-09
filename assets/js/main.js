console.log('im in')
document.addEventListener('DOMContentLoaded', () => {
    const domain = atob('amFjb3BvZG9uYXRpLml0')

    document.querySelectorAll('.email-link[data-string]').forEach(link => {
        const address = atob(link.dataset.string) + '@' + domain

        link.href = 'mailto:' + address
        link.textContent = address
        link.removeAttribute('data-string')
    })
})