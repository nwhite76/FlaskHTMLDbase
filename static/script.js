function findUser() {

    let username =
        document.getElementById("username").value;

    fetch(`/user/${username}`)
        .then(response => response.json())
        .then(data => {

            let result =
                document.getElementById("result");

            if (data.error) {

                result.innerHTML =
                    "<p>User not found</p>";

                return;
            }

            result.innerHTML = `
                <h2>User Details</h2>

                <p><strong>ID:</strong>
                ${data.UserID}</p>

                <p><strong>Username:</strong>
                ${data.Username}</p>

                <p><strong>Password Hash:</strong>
                ${data.PasswordHash}</p>
            `;
        });

}