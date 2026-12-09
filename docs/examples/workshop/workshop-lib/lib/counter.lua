local counter = {}

---@param previous integer
---@return integer
function counter.next(previous)
  return previous + 1
end

return counter
