local counter = require("__workshop-lib__.lib.counter")

commands.add_command("fde-count", {"command-help.fde-count"}, function(command)
  if not command.player_index then return end
  local player = game.get_player(command.player_index)
  if not player then return end

  local previous = storage.count or 0
  local total = counter.next(previous)
  storage.count = total
  player.print({"workshop.count", total})
end)
