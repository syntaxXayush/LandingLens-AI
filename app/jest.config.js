/** @type {import('jest').Config} */
module.exports = {
  testMatch: ['**/lib/__tests__/**/*.test.js'],
  transform: {
    '^.+\\.js$': ['babel-jest', {
      presets: [['@babel/preset-env', { targets: { node: 'current' } }]],
    }],
  },
  transformIgnorePatterns: [],
};
