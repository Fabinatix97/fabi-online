function Header(header)
	if header.identifier ~= "" then
		header.content = {
			pandoc.Link(header.content, "#" .. header.identifier),
		}
	end
	return header
end
