const cards = document.querySelectorAll(".card");
    let timeoutId;

    cards.forEach(function(element) {
        clearTimeout(timeoutId);
        const id = element.querySelector('.description').dataset.id;

            const xhr = new XMLHttpRequest();
            xhr.open('POST', '/ajax/hover', true)
            xhr.setRequestHeader('Content-Type', 'application/json;charset=UTF-8')

            xhr.onreadystatechange = function () {
                if (xhr.readyState === 4 && xhr.status === 200) {
                    const response = JSON.parse(xhr.responseText);

                element.querySelector('.description').textContent = response.result;
                }
            }
            
            element.addEventListener("mouseout", function() {
                timeoutId = setTimeout(() => {
                    element.querySelector('.description').textContent = "";
                }, 3)
            });
    });