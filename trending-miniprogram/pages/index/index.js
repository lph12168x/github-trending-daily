const { cloud } = require('../../utils/cloud')
const { formatNumber, formatDateCN } = require('../../utils/lang-colors')

Page({
  data: {
    loading: true,
    errorMsg: '',
    issues: [],
  },

  onLoad() {
    this.fetchList()
  },

  onPullDownRefresh() {
    this.fetchList(() => wx.stopPullDownRefresh())
  },

  fetchList(done) {
    this.setData({ loading: true, errorMsg: '' })
    cloud.database
      .from('trending_reports')
      .select('report_date, title, total_today, repo_count')
      .order('report_date', { ascending: false })
      .limit(60)
      .then(({ data, error }) => {
        if (error) {
          this.setData({ loading: false, errorMsg: '加载失败：' + (error.message || '网络异常，请稍后重试') })
        } else {
          const issues = (data || []).map((it) => ({
            ...it,
            dateCN: formatDateCN(it.report_date),
            totalText: formatNumber(it.total_today),
          }))
          this.setData({ loading: false, issues })
        }
        if (done) done()
      })
      .catch(() => {
        this.setData({ loading: false, errorMsg: '网络异常，请检查网络后重试' })
        if (done) done()
      })
  },

  openDetail(e) {
    const date = e.currentTarget.dataset.date
    wx.navigateTo({ url: '/pages/detail/detail?date=' + date })
  },
})
