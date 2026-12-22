#!/usr/bin/node
const request = require('request');

function getJson (url) {
  return new Promise((resolve, reject) => {
    request(url, (error, response, body) => {
      if (error) return reject(error);
      if (response.statusCode !== 200) {
        return reject(new Error(`HTTP ${response.statusCode}`));
      }
      resolve(body);
    });
  }).then(body => JSON.parse(body));
}

async function main () {
  const id = process.argv[2];
  const film = await getJson(`https://swapi-api.hbtn.io/api/films/${id}/`);
  const people = await Promise.all(film.characters.map(getJson));
  for (const person of people) {
    console.log(person.name);
  }
}

main().catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
