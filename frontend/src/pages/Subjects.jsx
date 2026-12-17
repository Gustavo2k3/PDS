import { useEffect, useState } from "react";
import { getSubjects, createSubject, updateSubject, deleteSubject, toggleArchiveSubject, getCached } from "../api/api";
import { Plus, Trash, Book, X, Archive, ArchiveRestore, Tag, Edit2 } from "lucide-react";
import ConfirmModal from "../components/ConfirmModal";

export default function Subjects() {
  const [subjects, setSubjects] = useState(() => getCached("subjects") || []);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [editingSubject, setEditingSubject] = useState(null);
  const [viewFilter, setViewFilter] = useState("active");
  const [formError, setFormError] = useState("");
  const [subjectToDelete, setSubjectToDelete] = useState(null);
  const [isDeleting, setIsDeleting] = useState(false);
  const [feedbackMessage, setFeedbackMessage] = useState("");

  // Form state
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");
  const [color, setColor] = useState("#4F46E5");
  const [tags, setTags] = useState("");

  async function loadSubjects() {
    try {
      const data = await getSubjects();
      setSubjects(data);
    } catch (err) {
      console.error(err);
    }
  }

  useEffect(() => {
    loadSubjects();
  }, []);

  function handleOpenCreateModal() {
    setEditingSubject(null);
    setFormError("");
    setName("");
    setDescription("");
    setColor("#4F46E5");
    setTags("");
    setIsModalOpen(true);
  }

  function handleOpenEditModal(subject) {
    setEditingSubject(subject);
    setFormError("");
    setName(subject.name || "");
    setDescription(subject.description || "");
    setColor(subject.color || "#4F46E5");
    setTags(subject.tags || "");
    setIsModalOpen(true);
  }

  async function handleSubmit(e) {
    e.preventDefault();
    setFormError("");
    const trimmedName = name.trim();
    if (!trimmedName) return;

    // Validação preventiva client-side (DEF-03 / DF09 / Duplicidade)
    if (trimmedName.length > 50) {
      setFormError("O nome da matéria não pode exceder o limite de 50 caracteres.");
      return;
    }
    if (description && description.length > 300) {
      setFormError("A descrição da matéria não pode exceder o limite de 300 caracteres.");
      return;
    }
    if (tags && tags.length > 100) {
      setFormError("As tags/categorias da matéria não podem exceder o limite de 100 caracteres.");
      return;
    }

    const isDuplicate = subjects.some(
      (s) =>
        s.name?.trim().toLowerCase() === trimmedName.toLowerCase() &&
        (!editingSubject || s.id !== editingSubject.id)
    );
    if (isDuplicate) {
      setFormError("Já existe uma matéria cadastrada com este nome.");
      return;
    }

    try {
      if (editingSubject) {
        await updateSubject(editingSubject.id, { name: trimmedName, description, color, tags });
      } else {
        await createSubject({ name: trimmedName, description, color, tags });
      }
      setIsModalOpen(false);
      setEditingSubject(null);
      setFormError("");
      setName("");
      setDescription("");
      setColor("#4F46E5");
      setTags("");
      loadSubjects();
    } catch (err) {
      const errorMsg = err.response?.data?.error || (editingSubject ? "Erro ao atualizar matéria" : "Erro ao criar matéria");
      setFormError(errorMsg);
    }
  }

  async function confirmDeleteSubject() {
    if (!subjectToDelete) return;
    setIsDeleting(true);
    try {
      const res = await deleteSubject(subjectToDelete.id);
      if (res && res.archived) {
        setFeedbackMessage(res.message || "A matéria possui sessões registradas e foi automaticamente arquivada conforme regra RN-003.");
      } else {
        setFeedbackMessage("");
      }
      setSubjectToDelete(null);
      loadSubjects();
    } catch (err) {
      setFeedbackMessage("Erro ao excluir ou arquivar matéria.");
      setSubjectToDelete(null);
    } finally {
      setIsDeleting(false);
    }
  }

  async function handleToggleArchive(id) {
    try {
      await toggleArchiveSubject(id);
      loadSubjects();
    } catch (err) {
      alert("Erro ao alterar arquivo");
    }
  }

  const activeSubjects = subjects.filter(s => !s.is_archived);
  const archivedSubjects = subjects.filter(s => s.is_archived);
  const displayedSubjects = viewFilter === "active" ? activeSubjects : archivedSubjects;

  return (
    <div className="space-y-6">
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Suas Matérias</h1>
          <p className="text-gray-500 dark:text-gray-400">Gerencie as disciplinas que você está estudando.</p>
        </div>
        <div className="flex items-center gap-3">
          <div className="bg-gray-100 dark:bg-gray-800 p-1 rounded-xl flex items-center">
            <button 
              onClick={() => setViewFilter('active')} 
              className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${viewFilter === 'active' ? 'bg-white dark:bg-gray-700 text-gray-900 dark:text-white shadow-sm' : 'text-gray-500 dark:text-gray-400'}`}
            >
              Ativas
            </button>
            <button 
              onClick={() => setViewFilter('archived')} 
              className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${viewFilter === 'archived' ? 'bg-white dark:bg-gray-700 text-gray-900 dark:text-white shadow-sm' : 'text-gray-500 dark:text-gray-400'}`}
            >
              Arquivadas
            </button>
          </div>
          <button
            onClick={handleOpenCreateModal}
            className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-xl flex items-center gap-2 font-medium transition-colors shadow-lg shadow-indigo-500/20"
          >
            <Plus className="w-5 h-5" /> Nova Matéria
          </button>
        </div>
      </div>

      {feedbackMessage && (
        <div className="bg-indigo-50 dark:bg-indigo-900/30 border border-indigo-200 dark:border-indigo-700 text-indigo-800 dark:text-indigo-200 px-4 py-3 rounded-xl flex items-center justify-between gap-3 text-sm">
          <span>{feedbackMessage}</span>
          <button onClick={() => setFeedbackMessage("")} className="text-indigo-500 hover:text-indigo-700 dark:hover:text-indigo-300">
            <X className="w-4 h-4" />
          </button>
        </div>
      )}

      {displayedSubjects.length === 0 ? (
        <div className="text-center py-20 bg-white dark:bg-gray-800 rounded-2xl border border-dashed border-gray-300 dark:border-gray-700">
          <div className="w-16 h-16 bg-indigo-50 dark:bg-indigo-900/30 text-indigo-500 dark:text-indigo-400 rounded-full flex items-center justify-center mx-auto mb-4">
            {viewFilter === 'active' ? <Book className="w-8 h-8" /> : <Archive className="w-8 h-8" />}
          </div>
          <h3 className="text-lg font-medium text-gray-900 dark:text-white">{viewFilter === 'active' ? 'Nenhuma matéria ativa' : 'Nenhuma matéria arquivada'}</h3>
          <p className="text-gray-500 dark:text-gray-400">{viewFilter === 'active' ? 'Clique em "Nova Matéria" para começar.' : 'Sua lista está limpa.'}</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {displayedSubjects.map((s) => (
            <div key={s.id} className={`bg-white dark:bg-gray-800 p-6 rounded-2xl shadow-sm border border-gray-100 dark:border-gray-700 hover:shadow-md transition-all relative overflow-hidden group flex flex-col justify-between ${s.is_archived ? 'opacity-80' : ''}`}>
              <div className="absolute top-0 left-0 w-2 h-full" style={{ backgroundColor: s.color || '#4F46E5' }}></div>

              <div>
                {/* Cabeçalho do Card com Fixação de Layout e Botões Sempre Visíveis (DEF-04) */}
                <div className="flex justify-between items-start gap-3 mb-4">
                  <h3 
                    className="text-xl font-bold text-gray-900 dark:text-white min-w-0 flex-1 break-words line-clamp-2"
                    title={s.name}
                  >
                    {s.name}
                  </h3>
                  
                  <div className="flex items-center gap-1 shrink-0 bg-gray-50 dark:bg-gray-700/60 rounded-xl p-1 border border-gray-100 dark:border-gray-700 shadow-sm">
                    <button
                      onClick={() => handleOpenEditModal(s)}
                      className="text-gray-500 hover:text-indigo-600 dark:text-gray-300 dark:hover:text-indigo-400 transition-colors rounded-lg p-1.5 hover:bg-white dark:hover:bg-gray-600"
                      title="Editar Matéria (RF-002)"
                    >
                      <Edit2 className="w-4 h-4" />
                    </button>
                    <button
                      onClick={() => handleToggleArchive(s.id)}
                      className="text-gray-500 hover:text-amber-600 dark:text-gray-300 dark:hover:text-amber-400 transition-colors rounded-lg p-1.5 hover:bg-white dark:hover:bg-gray-600"
                      title={s.is_archived ? "Desarquivar" : "Arquivar"}
                    >
                      {s.is_archived ? <ArchiveRestore className="w-4 h-4" /> : <Archive className="w-4 h-4" />}
                    </button>
                    <button
                      onClick={() => setSubjectToDelete(s)}
                      className="text-gray-500 hover:text-red-600 dark:text-gray-300 dark:hover:text-red-400 transition-colors rounded-lg p-1.5 hover:bg-white dark:hover:bg-gray-600"
                      title="Excluir"
                    >
                      <Trash className="w-4 h-4" />
                    </button>
                  </div>
                </div>

                <p className="text-gray-600 dark:text-gray-300 text-sm mb-4 break-words line-clamp-3">{s.description || "Sem descrição"}</p>

                {s.tags && (
                  <div className="flex flex-wrap items-center gap-2 mb-4 overflow-hidden">
                    <Tag className="w-4 h-4 text-gray-400 shrink-0" />
                    {s.tags.split(',').slice(0, 6).map((tag, idx) => (
                      <span key={`${tag}-${idx}`} className="text-xs px-2 py-0.5 bg-gray-100 dark:bg-gray-700 text-gray-600 dark:text-gray-300 rounded-md max-w-[180px] truncate" title={tag.trim()}>
                        {tag.trim()}
                      </span>
                    ))}
                  </div>
                )}
              </div>

              {s.is_archived === 1 && (
                <div className="flex items-center gap-2 mt-auto pt-4 border-t border-gray-50 dark:border-gray-700">
                  <span className="text-xs font-medium px-2 py-1 bg-amber-100 dark:bg-amber-900/30 text-amber-700 dark:text-amber-300 rounded-lg">
                    Arquivada (Histórico preservado)
                  </span>
                </div>
              )}
            </div>
          ))}
        </div>
      )}

      {/* Modal Criar / Editar Matéria com Restrição MaxLength={50} (DEF-03) */}
      {isModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm p-4 animate-fadeIn">
          <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-2xl w-full max-w-md p-6 border border-gray-100 dark:border-gray-700">
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-xl font-bold text-gray-900 dark:text-white">
                {editingSubject ? "Editar Matéria" : "Nova Matéria"}
              </h2>
              <button 
                onClick={() => { setIsModalOpen(false); setEditingSubject(null); }} 
                className="text-gray-400 hover:text-gray-600 dark:hover:text-gray-200"
              >
                <X className="w-6 h-6" />
              </button>
            </div>

            <form onSubmit={handleSubmit} className="space-y-4">
              {formError && (
                <div className="bg-red-50 dark:bg-red-900/30 border border-red-200 dark:border-red-800 text-red-700 dark:text-red-300 px-3 py-2.5 rounded-xl text-sm">
                  {formError}
                </div>
              )}
              <div>
                <div className="flex justify-between items-center mb-1">
                  <label className="block text-sm font-medium text-gray-700 dark:text-gray-300">
                    Nome da Matéria <span className="text-red-500">*</span>
                  </label>
                  <span className={`text-xs font-mono ${name.length >= 50 ? 'text-red-500 font-bold' : name.length > 40 ? 'text-amber-500 font-medium' : 'text-gray-400'}`}>
                    {name.length}/50
                  </span>
                </div>
                <input
                  type="text"
                  required
                  maxLength={50}
                  value={name}
                  onChange={e => setName(e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 outline-none bg-white dark:bg-gray-700 dark:text-white transition-all"
                  placeholder="Ex: Cálculo I (máx. 50 caracteres)"
                />
              </div>

              <div>
                <div className="flex justify-between items-center mb-1">
                  <label className="block text-sm font-medium text-gray-700 dark:text-gray-300">Descrição</label>
                  <span className={`text-xs font-mono ${description.length >= 300 ? 'text-red-500 font-bold' : description.length > 250 ? 'text-amber-500 font-medium' : 'text-gray-400'}`}>
                    {description.length}/300
                  </span>
                </div>
                <textarea
                  maxLength={300}
                  value={description}
                  onChange={e => setDescription(e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 outline-none bg-white dark:bg-gray-700 dark:text-white"
                  placeholder="Opcional (máx. 300 caracteres)..."
                  rows="3"
                />
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <div className="flex justify-between items-center mb-1">
                    <label className="block text-sm font-medium text-gray-700 dark:text-gray-300">Tags / Categoria</label>
                    <span className={`text-xs font-mono ${tags.length >= 100 ? 'text-red-500 font-bold' : tags.length > 80 ? 'text-amber-500 font-medium' : 'text-gray-400'}`}>
                      {tags.length}/100
                    </span>
                  </div>
                  <input
                    type="text"
                    maxLength={100}
                    value={tags}
                    onChange={e => setTags(e.target.value)}
                    className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-indigo-500 outline-none bg-white dark:bg-gray-700 dark:text-white"
                    placeholder="Ex: Semestre 1, Dev"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Cor</label>
                  <div className="flex items-center gap-2 h-[42px]">
                    <input
                      type="color"
                      value={color}
                      onChange={e => setColor(e.target.value)}
                      className="h-full w-20 p-1 rounded cursor-pointer bg-white dark:bg-gray-700"
                    />
                  </div>
                </div>
              </div>

              <button type="submit" className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-3 rounded-xl transition-colors shadow-lg shadow-indigo-500/20 active:scale-95">
                {editingSubject ? "Salvar Alterações" : "Salvar Matéria"}
              </button>
            </form>
          </div>
        </div>
      )}

      <ConfirmModal
        isOpen={Boolean(subjectToDelete)}
        title="Excluir Matéria"
        message={`Tem certeza que deseja excluir a matéria "${subjectToDelete?.name || ""}"? Caso possua sessões registradas, ela será arquivada automaticamente para preservar seu histórico acadêmico (RN-003).`}
        confirmLabel="Excluir"
        cancelLabel="Cancelar"
        loading={isDeleting}
        onConfirm={confirmDeleteSubject}
        onCancel={() => setSubjectToDelete(null)}
      />
    </div>
  );
}
