// 云服务客户端 —— 全局唯一实例
// endpoint / publishableKey 来自 publicConfig（小程序端使用固定网关，发布流程会自动注册到微信 request 合法域名）
const { createMiniProgramWorkBuddyCloud } = require('@tencent-ai/workbuddy-cloud-sdk/miniprogram')
const { createDiagnosticWx } = require('./workbuddy-cloud-diagnostics')

const publicConfig = {
  endpoint: 'https://mp-api.app.workbuddy.host',
  publishableKey: 'wbpk_MQ5j7D69K4utdUe4nVEp6w_DcmxUQ4F2oSEkPNTJlfw53208u0QfZXa',
}

const cloud = createMiniProgramWorkBuddyCloud({
  endpoint: publicConfig.endpoint,
  publishableKey: publicConfig.publishableKey,
  wx: createDiagnosticWx(wx),
})

module.exports = { cloud, publicConfig }
