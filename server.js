
const express = require("express");
const cors = require("cors");

const app = express();

app.use(cors());
app.use(express.json());



app.get("/", (req, res) => {

    res.send(`
    
    <h1>💼 Job Board Website</h1>

    <h2>Backend Running Successfully</h2>

    <a href="/jobs">
        View Jobs
    </a>

    `);

});



const jobs = [

    {
        id: 1,
        title: "Frontend Developer",
        company: "Google",
        location: "Hyderabad",
        salary: "8 LPA"
    },

    {
        id: 2,
        title: "Backend Developer",
        company: "Microsoft",
        location: "Bangalore",
        salary: "10 LPA"
    },

    {
        id: 3,
        title: "Full Stack Developer",
        company: "Amazon",
        location: "Chennai",
        salary: "12 LPA"
    }

];



app.get("/jobs", (req, res) => {

    let output = `
    
    <h1>💼 Available Jobs</h1>
    
    `;

    jobs.forEach(job => {

        output += `

        <div style="
            border:1px solid black;
            padding:20px;
            margin:20px;
        ">

            <h2>${job.title}</h2>

            <p><b>Company:</b> ${job.company}</p>

            <p><b>Location:</b> ${job.location}</p>

            <p><b>Salary:</b> ${job.salary}</p>

            <a href="/job/${job.id}">
                View Details
            </a>

        </div>

        `;

    });

    res.send(output);

});



app.get("/job/:id", (req, res) => {

    const id = req.params.id;

    const job = jobs.find(j => j.id == id);

    if (!job) {

        return res.send("<h1>Job Not Found</h1>");

    }

    res.send(`

    <h1>${job.title}</h1>

    <p><b>Company:</b> ${job.company}</p>

    <p><b>Location:</b> ${job.location}</p>

    <p><b>Salary:</b> ${job.salary}</p>

    <p>
        This is a great opportunity for developers.
    </p>

    <button>
        Apply Now
    </button>

    <br><br>

    <a href="/jobs">
        Back
    </a>

    `);

});



app.listen(5000, () => {

    console.log("Server Running on Port 5000");

});