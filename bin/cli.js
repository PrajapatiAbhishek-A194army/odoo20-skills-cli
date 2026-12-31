#!/usr/bin/env node

const fs = require('fs');
const path = require('path');

const availableSkillsDir = path.join(__dirname, '..', 'skills');
const availableSkills = fs.readdirSync(availableSkillsDir).filter(file =>
  fs.statSync(path.join(availableSkillsDir, file)).isDirectory()
);

// Default to 'odoo20-development' if no argument is passed, or use the provided name
const skillName = process.argv[2] || (availableSkills.length === 1 ? availableSkills[0] : null);

if (!skillName) {
  console.log('Usage: npx odoo20-skills <skill-name>');
  console.log('Available skills:', availableSkills.join(', '));
  process.exit(1);
}

const sourceSkillPath = path.join(availableSkillsDir, skillName);
if (!fs.existsSync(sourceSkillPath)) {
  console.error(`Error: Skill "${skillName}" not found.`);
  console.log('Available skills:', availableSkills.join(', '));
  process.exit(1);
}

// 1. Copy the entire skill folder (examples, metadata, references, SKILL.md)
const workspaceRoot = process.cwd();
const targetSkillPath = path.join(workspaceRoot, '.agents', 'skills', skillName);

fs.mkdirSync(path.dirname(targetSkillPath), { recursive: true });
fs.cpSync(sourceSkillPath, targetSkillPath, { recursive: true });
console.log(`✔ Installed "${skillName}" into .agents/skills/${skillName}`);

// 2. Append to .gitignore
const gitignorePath = path.join(workspaceRoot, '.gitignore');
const ignoreEntry = `.agents/skills/${skillName}/`;

let gitignoreContent = '';
if (fs.existsSync(gitignorePath)) {
  gitignoreContent = fs.readFileSync(gitignorePath, 'utf8');
}

const lines = gitignoreContent.split(/\r?\n/).map(line => line.trim());
if (!lines.includes(ignoreEntry)) {
  const prefix = gitignoreContent.length > 0 && !gitignoreContent.endsWith('\n') ? '\n' : '';
  fs.appendFileSync(gitignorePath, `${prefix}${ignoreEntry}\n`);
  console.log(`✔ Added "${ignoreEntry}" to .gitignore`);
} else {
  console.log(`ℹ "${ignoreEntry}" is already in .gitignore`);
}
