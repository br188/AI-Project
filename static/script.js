document.getElementById('punchline-form').addEventListener('submit', async function(event) {
    event.preventDefault();

    const setup = document.getElementById('setup').value;
    const punchlinesList = document.getElementById('punchlines-list');
    punchlinesList.innerHTML = '<li>Loading...</li>';

    try {
        const response = await fetch('/punchline', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ setup: setup }),
        });

        if (!response.ok) {
            throw new Error('Something went wrong');
        }

        const data = await response.json();

        punchlinesList.innerHTML = '';
        if (data.punchlines && data.punchlines.length > 0) {
            data.punchlines.forEach(punchline => {
                const li = document.createElement('li');
                li.textContent = punchline;
                punchlinesList.appendChild(li);
            });
        } else {
            punchlinesList.innerHTML = '<li>No punchlines found.</li>';
        }
    } catch (error) {
        punchlinesList.innerHTML = `<li>Error: ${error.message}</li>`;
    }
});
