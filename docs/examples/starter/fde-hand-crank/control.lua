-- Based on Eradicator’s public-domain Hand Crank Generator.
-- https://github.com/lossycrypt/eradicators-hand-crank-generator

---@param event EventData.CustomInputEvent
local function turn_crank(event)
  local player = game.get_player(event.player_index)
  if not player then return end

  local target = player.selected
  if not target or target.type ~= "accumulator"
      or target.force ~= player.force or not player.can_reach_entity(target) then
    player.print({"fde-hand-crank.hint"})
    return
  end

  local capacity = target.electric_buffer_size
  if not capacity then return end

  target.energy = math.min(target.energy + 100000, capacity)
  player.print({"fde-hand-crank.charge", math.floor(target.energy / 1000)})
end

script.on_event("fde-crank", turn_crank)
