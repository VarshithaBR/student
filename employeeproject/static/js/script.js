async function saveEmployee(){

    const data = {

        employee_id:
        document.getElementById(
            "employee_id"
        ).value,

        first_name:
        document.getElementById(
            "first_name"
        ).value,

        last_name:
        document.getElementById(
            "last_name"
        ).value,

        email:
        document.getElementById(
            "email"
        ).value
    };

    const response =
    await fetch(
        "/add-employee/",
        {
            method:"POST",

            headers:{
                "Content-Type":
                "application/json"
            },

            body:
            JSON.stringify(data)
        }
    );

    const result =
    await response.json();

    alert(result.message);
}