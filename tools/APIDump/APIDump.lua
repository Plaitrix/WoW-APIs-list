-- APIDump: copies the game's built-in API documentation (the data behind /api)
-- into SavedVariables so it can be turned into the WoW-APIs-list reference.
-- Usage: /apidump, then /reload (or log out). The file is written to
-- WTF/Account/<ACCOUNT>/SavedVariables/APIDump.lua

local LoadAddOn = (C_AddOns and C_AddOns.LoadAddOn) or LoadAddOn

-- Back-references and mixin methods added by Blizzard_APIDocumentation; skipped to avoid cycles.
local SKIP = { System = true, Function = true, Event = true, Table = true }

local function copy(value, seen)
	local kind = type(value)
	if kind == "string" or kind == "number" or kind == "boolean" then return value end
	if kind ~= "table" or seen[value] then return nil end
	seen[value] = true
	local out = {}
	for k, v in pairs(value) do
		if not SKIP[k] and type(v) ~= "function" then
			out[k] = copy(v, seen)
		end
	end
	seen[value] = nil
	return out
end

local function Dump()
	if not APIDocumentation then LoadAddOn("Blizzard_APIDocumentation") end
	LoadAddOn("Blizzard_APIDocumentationGenerated")
	if not (APIDocumentation and APIDocumentation.systems) then
		print("|cffff5555APIDump:|r could not load Blizzard_APIDocumentation. Try typing /api once, then /apidump again.")
		return
	end

	local version, build, date, interface = GetBuildInfo()
	local db = {
		meta = { version = version, build = build, buildDate = date, interface = interface,
			project = WOW_PROJECT_ID, dumped = time() },
		systems = {},
		tables = {},
	}
	local nf, ne = 0, 0
	for _, system in ipairs(APIDocumentation.systems) do
		table.insert(db.systems, copy(system, {}))
		nf = nf + #(system.Functions or {})
		ne = ne + #(system.Events or {})
	end
	-- Shared tables (enums/structures) that don't belong to a system.
	for _, tbl in ipairs(APIDocumentation.tables or {}) do
		if not tbl.System then table.insert(db.tables, copy(tbl, {})) end
	end
	APIDumpDB = db
	print(("|cff33ff99APIDump:|r saved %d systems, %d functions, %d events, %d shared tables from %s (%s). Type /reload to write the file.")
		:format(#db.systems, nf, ne, #db.tables, tostring(version), tostring(interface)))
end

SLASH_APIDUMP1 = "/apidump"
SlashCmdList.APIDUMP = Dump
