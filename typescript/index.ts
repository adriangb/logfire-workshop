import 'dotenv/config'
import * as logfire from 'logfire'

logfire.configure({
  advanced: {
    baseUrl: 'https://api-eu.logfire.dev',
  },
  serviceName: 'example-node-script',
  serviceVersion: '1.0.0',
  environment: 'staging',
  diagLogLevel: logfire.DiagLogLevel.INFO,
  codeSource: {
    repository: 'https://github.com/pydantic/pydantic',
    revision: 'master',
  },
  token: '<your token>',
})


logfire.info('Hello from Node.js', {
  'attribute-key': 'attribute-value'
}, {
  tags: ['example', 'example2']
})
