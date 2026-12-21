const { cloud } = require('../../utils/cloud')
const { langColor, formatNumber, formatDateCN } = require('../../utils/lang-colors')

Page({
  data: {
    loading: true,
    errorMsg: '',
    date: '',
    dateCN: '',
    repoCount: 0,
    totalText: '0',
    repos: [],
  },

  onLoad(options) {
    this.setData({ date: options.date || '' })
    this.fetchReport()
  },

  fetchReport() {
    const date = this.data.date
    if (!date) {
      this.setData({ loading: false, errorMsg: '缺少日期参数' })
      return
    }
    this.setData({ loading: true, errorMsg: '' })
    cloud.database
      .from('trending_reports')
      .select('report_date, total_today, repo_count, repos')
      .eq('report_date', date)
      .maybeSingle()
      .then(({ data, error }) => {
        if (error) {
          this.setData({ loading: false, errorMsg: '加载失败：' + (error.message || '网络异常，请稍后重试') })
          return
        }
        if (!data) {
          this.setData({ loading: false, errorMsg: '未找到该期日报' })
          return
        }
        const repos = (data.repos || []).map((r, i) => ({
          rank: r.rank || i + 1,
          name: r.name,
          url: r.url,
          lang: r.lang || '',
          color: langColor(r.lang),
          desc: r.desc || '',
          totalText: formatNumber(r.total_stars),
          todayText: formatNumber(r.today_stars),
        }))
        this.setData({
          loading: false,
          dateCN: formatDateCN(data.report_date),
          repoCount: data.repo_count || repos.length,
          totalText: formatNumber(data.total_today),
          repos,
        })
        wx.setNavigationBarTitle({ title: '日报 · ' + formatDateCN(data.report_date) })
      })
      .catch(() => {
        this.setData({ loading: false, errorMsg: '网络异常，请检查网络后重试' })
      })
  },

  copyLink(e) {
    const url = e.currentTarget.dataset.url
    if (!url) return
    wx.setClipboardData({
      data: url,
      success() {
        wx.showToast({ title: '链接已复制', icon: 'success' })
      },
    })
  },
})
