const {contract, results, revision} = JSON.parse(document.querySelector('#data').textContent)
const byId = id => document.getElementById(id)
const add = (parent, tag, text) => {
  const node = document.createElement(tag)
  node.textContent = text
  parent.append(node)
  return node
}
byId('goal').textContent = contract.goal
byId('version').textContent = contract.scope + '  /  版本 ' + revision.slice(0, 12)
byId('files').textContent = contract.files.join(' · ')
const entries = []
for (const story of contract.stories || []) {
  add(byId('goal'), 'span', story.id + ' 作为' + story.role + '，我想' + story.goal + '，以便' + story.benefit + '。')
}
for (const item of contract.cases) {
  const label = item.story ? item.story + ' / ' + item.id : item.id
  const row = results.find(r => r.id.trim() === item.id.trim())
  if (item.mode === 'auto') {
    add(byId('auto'), 'strong', label + ' · ' + row.status)
    add(byId('auto'), 'p', row.evidence || item.then)
    continue
  }
  const box = add(byId('cases'), 'fieldset', '')
  add(box, 'strong', label + ' · ' + item.given)
  add(box, 'p', item.when)
  add(box, 'p', '预期结果　' + item.then)
  if (row.status !== 'pending') {
    add(box, 'p', (row.revision === revision ? '已有记录' : '版本已变，需要复审') +
      '　' + row.reviewer + ' / ' + row.status + ' / ' + row.evidence)
  }
  const choice = add(add(box, 'label', '结论'), 'select', '')
  choice.add(new Option('待验收', 'pending'))
  choice.add(new Option('通过', 'pass'))
  choice.add(new Option('退回修改', 'fail'))
  const note = add(add(box, 'label', '实际结果与修改意见'), 'textarea', '')
  note.rows = 2
  entries.push({row, choice, note})
}
document.querySelector('form').onsubmit = event => {
  event.preventDefault()
  const message = document.querySelector('[role=status]')
  if (entries.some(e => e.choice.value !== 'pending' && !e.note.value.trim())) {
    message.textContent = '请补充每个已审场景的实际结果。'
    return
  }
  const output = results.map(row => {
    const e = entries.find(item => item.row === row)
    if (!e) return row
    if (e.choice.value === 'pending') return {id:row.id, status:'pending'}
    return {id:row.id, status:e.choice.value, role:'human', reviewer:byId('person').value.trim(),
      evidence:e.note.value.trim(), reviewedAt:new Date().toISOString(), revision}
  })
  const link = document.createElement('a')
  link.href = URL.createObjectURL(new Blob([JSON.stringify(output,null,2)], {type:'application/json'}))
  link.download = 'review-' + revision.slice(0,12) + '.json'
  link.click()
  setTimeout(() => URL.revokeObjectURL(link.href), 1000)
  message.textContent = '已生成 ' + link.download + '，请运行检查器核对当前文件。'
}
