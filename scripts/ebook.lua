-- Ebook polish, applied to the EPUB build only.
--  * Callout blockquotes ("> **Evidence check:** ...") become labeled boxes.
--  * The italic line under each chapter title becomes a styled subtitle.
--  * The bold case-file line becomes a styled "case-meta" block.
--  * "Chapter 10", "Chapters 5 and 6", "Ch. 6, 34", "Appendix D" become links.

local CALLOUTS = {
  ["Where the analogy breaks"] = "analogy",
  ["Evidence check"] = "evidence",
  ["Above your pay grade"] = "paygrade",
  ["Not legal advice"] = "legal",
  ["Swap test"] = "check",
  ["Check your own team"] = "check",
  ["Check your own stack"] = "check",
  ["Check your own hop"] = "check",
  ["Field note"] = "fieldnote",
}

local function callout_kind(label)
  if CALLOUTS[label] then return CALLOUTS[label] end
  if label:match("^Regulatory snapshot") then return "snapshot" end
  return nil
end

function BlockQuote(bq)
  local first = bq.content[1]
  if not first or first.t ~= "Para" then return nil end
  local lead = first.content[1]
  if not lead or lead.t ~= "Strong" then return nil end
  local label = pandoc.utils.stringify(lead):gsub(":%s*$", "")
  local kind = callout_kind(label)
  if not kind then return nil end
  -- drop the bold label and the space after it
  first.content:remove(1)
  if first.content[1] and first.content[1].t == "Space" then first.content:remove(1) end
  local blocks = pandoc.List({ pandoc.Div(pandoc.Para({ pandoc.Str(label) }), pandoc.Attr("", { "callout-label" })) })
  blocks:extend(bq.content)
  return pandoc.Div(blocks, pandoc.Attr("", { "callout", "callout-" .. kind }))
end

-- Subtitle (italic-only paragraph) and case meta (bold-only paragraph) right after an H1.
function Blocks(blocks)
  local out = pandoc.List()
  local after_h1 = 0
  for _, b in ipairs(blocks) do
    if b.t == "Header" and b.level == 1 then
      after_h1 = 2
      out:insert(b)
    elseif after_h1 > 0 and b.t == "Para" and #b.content == 1 and b.content[1].t == "Emph" then
      out:insert(pandoc.Div(pandoc.Para(b.content[1].content), pandoc.Attr("", { "subtitle" })))
      after_h1 = after_h1 - 1
    elseif after_h1 > 0 and b.t == "Para" and #b.content == 1 and b.content[1].t == "Strong" then
      out:insert(pandoc.Div(pandoc.Para(b.content[1].content), pandoc.Attr("", { "case-meta" })))
      after_h1 = 0
    else
      after_h1 = 0
      out:insert(b)
    end
  end
  return out
end

-- Cross-reference links ------------------------------------------------------

local function chapter_target(n)
  n = tonumber(n)
  if n and n >= 1 and n <= 49 then return string.format("#ch-%02d", n) end
  return nil
end

local function link_number(s)
  -- "10", "10,", "10)", "10.", "10;" -> link on the digits, keep the punctuation
  local num, rest = s:match("^(%d+)(%p*)$")
  if not num then return nil end
  local target = chapter_target(num)
  if not target then return nil end
  local res = { pandoc.Link({ pandoc.Str(num) }, target) }
  if rest ~= "" then table.insert(res, pandoc.Str(rest)) end
  return res, rest
end

function Inlines(inlines)
  local out = pandoc.List()
  local i = 1
  while i <= #inlines do
    local el = inlines[i]
    local word = el.t == "Str" and el.text or nil
    local lead = word and (word:match("^%(?Chapters?$") or word:match("^%(?Ch%.$"))
    local appx = word and word:match("^%(?Appendix$")
    if lead and inlines[i + 1] and inlines[i + 1].t == "Space" then
      out:insert(el)
      local j = i + 1
      -- consume: Space, number, then optional ", N" / "and N" / "to N" / "or N"
      while inlines[j] and inlines[j].t == "Space" and inlines[j + 1] and inlines[j + 1].t == "Str" do
        local tok = inlines[j + 1].text
        local linked, rest = link_number(tok)
        if linked then
          out:insert(inlines[j])
          out:extend(linked)
          j = j + 2
          if rest ~= "" and rest ~= "," then break end
        elseif (tok == "and" or tok == "to" or tok == "or") and inlines[j + 2] and inlines[j + 2].t == "Space"
            and inlines[j + 3] and inlines[j + 3].t == "Str" and inlines[j + 3].text:match("^%d") then
          out:insert(inlines[j])
          out:insert(inlines[j + 1])
          j = j + 2
        else
          break
        end
      end
      i = j
    elseif appx and inlines[i + 1] and inlines[i + 1].t == "Space" and inlines[i + 2] and inlines[i + 2].t == "Str" then
      local letter, rest = inlines[i + 2].text:match("^([A-F])(%p*)$")
      if letter then
        out:insert(el)
        out:insert(inlines[i + 1])
        out:insert(pandoc.Link({ pandoc.Str(letter) }, "#appendix-" .. letter:lower()))
        if rest ~= "" then out:insert(pandoc.Str(rest)) end
        i = i + 3
      else
        out:insert(el)
        i = i + 1
      end
    else
      out:insert(el)
      i = i + 1
    end
  end
  return out
end

-- Links inside headings would be odd; strip them back out.
function Header(h)
  return h:walk({ Link = function(l) return l.content end })
end

return {
  { Inlines = Inlines },
  { BlockQuote = BlockQuote },
  { Blocks = Blocks },
  { Header = Header },
}
